import csv
import io
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "json" / "illust.csv"
ILLUST_DIR = ROOT / "illusts"
TWITTER_EPOCH_MS = 1288834974657
JST = timezone(timedelta(hours=9))
STATUS_RE = re.compile(r"(?:twitter|x)\.com/[^/]+/status(?:es)?/(\d+)")


def read_rows():
    text = CSV_PATH.read_bytes().decode("shift-jis")
    return list(csv.reader(io.StringIO(text)))


def write_rows(rows):
    out = io.StringIO(newline="")
    writer = csv.writer(out, delimiter=",", quotechar='"', quoting=csv.QUOTE_MINIMAL, lineterminator="\r\n")
    writer.writerows(rows)
    CSV_PATH.write_bytes(out.getvalue().encode("shift-jis"))


def numeric_pngs():
    files = []
    for path in ILLUST_DIR.glob("*.png"):
        try:
            num = int(path.stem)
        except ValueError:
            continue
        files.append((num, path))
    return sorted(files)


def format_date(date):
    return f"{date.year}/{date.month}/{date.day}"


def twitter_status_date(url):
    match = STATUS_RE.search(url or "")
    if not match:
        return ""
    timestamp_ms = (int(match.group(1)) >> 22) + TWITTER_EPOCH_MS
    posted_at = datetime.fromtimestamp(timestamp_ms / 1000, tz=timezone.utc).astimezone(JST)
    return format_date(posted_at)


def png_creation_date(info):
    value = str(info.get("Creation Time") or info.get("DateTime") or "").strip()
    match = re.match(r"(\d{4})[:/-](\d{1,2})[:/-](\d{1,2})", value)
    if not match:
        return ""
    try:
        created_at = datetime(*map(int, match.groups()))
    except ValueError:
        return ""
    return format_date(created_at)


def ensure_columns(headers, data_rows, names):
    indexes = {}
    for name in names:
        if name not in headers:
            headers.append(name)
            for row in data_rows:
                row.append("")
        indexes[name] = headers.index(name)
    return indexes


def main():
    if not ILLUST_DIR.is_dir():
        raise SystemExit("illusts/ がありません")

    rows = read_rows()
    if not rows:
        raise SystemExit("json/illust.csv が空です")

    headers = rows[0]
    width_index = headers.index("width")
    height_index = headers.index("height")
    size_index = headers.index("size")

    data_rows = rows[1:]
    for row in data_rows:
        if len(row) < len(headers):
            row.extend([""] * (len(headers) - len(row)))

    derived_indexes = ensure_columns(headers, data_rows, ["twitterDate", "fileCreatedAt"])
    twitter_index = headers.index("twitter")

    by_num = {}
    for row in data_rows:
        if row and row[0]:
            try:
                by_num[int(row[0])] = row
            except ValueError:
                pass

    updated = 0
    added = 0
    derived_updated = 0
    twitter_dates = 0
    file_dates = 0
    files = numeric_pngs()
    for num, path in files:
        with Image.open(path) as img:
            width, height = img.size
            file_created = png_creation_date(img.info)
        size = path.stat().st_size

        row = by_num.get(num)
        is_new = row is None
        if is_new:
            row = [""] * len(headers)
            row[0] = str(num)
            data_rows.append(row)
            by_num[num] = row
            added += 1

        values = [str(width), str(height), str(size)]
        indexes = [width_index, height_index, size_index]
        if any(row[index] != value for index, value in zip(indexes, values)):
            row[width_index], row[height_index], row[size_index] = values
            if not is_new:
                updated += 1

        twitter_date = twitter_status_date(row[twitter_index])
        if twitter_date:
            twitter_dates += 1
        if file_created:
            file_dates += 1
        derived_values = {
            derived_indexes["twitterDate"]: twitter_date,
            derived_indexes["fileCreatedAt"]: file_created,
        }
        for index, value in derived_values.items():
            if row[index] != value:
                row[index] = value
                derived_updated += 1

    pruned = 0
    if "--prune" in sys.argv:
        present = {num for num, path in files}
        for num, row in by_num.items():
            if num not in present and (row[width_index] or row[height_index] or row[size_index]):
                row[width_index] = row[height_index] = row[size_index] = ""
                pruned += 1

    data_rows.sort(key=lambda row: int(row[0]) if row and row[0].lstrip("-").isdigit() else 0)
    write_rows([headers] + data_rows)
    print(
        f"updated: {updated}, added: {added}, pruned: {pruned}, "
        f"derived updated: {derived_updated}, twitterDate: {twitter_dates}, fileCreatedAt: {file_dates}"
    )


if __name__ == "__main__":
    main()
