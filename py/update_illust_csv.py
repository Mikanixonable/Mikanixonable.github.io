import csv
import io
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "json" / "illust.csv"
ILLUST_DIR = ROOT / "illusts"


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
    by_num = {}
    for row in data_rows:
        if len(row) < len(headers):
            row.extend([""] * (len(headers) - len(row)))
        if row and row[0]:
            try:
                by_num[int(row[0])] = row
            except ValueError:
                pass

    updated = 0
    added = 0
    files = numeric_pngs()
    for num, path in files:
        with Image.open(path) as img:
            width, height = img.size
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

    pruned = 0
    if "--prune" in sys.argv:
        present = {num for num, path in files}
        for num, row in by_num.items():
            if num not in present and (row[width_index] or row[height_index] or row[size_index]):
                row[width_index] = row[height_index] = row[size_index] = ""
                pruned += 1

    data_rows.sort(key=lambda row: int(row[0]) if row and row[0].lstrip("-").isdigit() else 0)
    write_rows([headers] + data_rows)
    print(f"updated: {updated}, added: {added}, pruned: {pruned}")


if __name__ == "__main__":
    main()
