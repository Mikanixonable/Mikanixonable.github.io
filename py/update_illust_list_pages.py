import csv
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "json" / "illust.csv"

PAGES = [
    ("3.html", "Mikanixonable's all 2D works", "全イラスト、重め", lambda num: True),
    ("10.html", "作品番号0~99のイラスト", "作品番号0~99のイラスト", lambda num: 0 <= num <= 99),
    ("11.html", "作品番号100~199のイラスト", "作品番号100~199のイラスト", lambda num: 100 <= num <= 199),
    ("12.html", "作品番号200~299のイラスト", "作品番号200~299のイラスト", lambda num: 200 <= num <= 299),
    ("13.html", "作品番号300~399のイラスト", "作品番号300~399のイラスト", lambda num: 300 <= num <= 399),
    ("14.html", "作品番号400~499のイラスト", "作品番号400~499のイラスト", lambda num: 400 <= num <= 499),
    ("15.html", "作品番号500~599のイラスト", "作品番号500~599のイラスト", lambda num: 500 <= num <= 599),
    ("20.html", "作品番号がマイナスのイラスト", "2019年以前の作品番号を振る前のイラストに遡及的に負の作品番号のファイル名を振り機械的に表示", lambda num: num < 0),
]


def read_illustrations():
    rows = []
    with CSV_PATH.open(encoding="cp932", newline="") as file:
        for row in csv.DictReader(file):
            try:
                num = int((row.get("num") or "").strip())
                width = int(row.get("width") or 0)
                height = int(row.get("height") or 0)
                size = int(row.get("size") or 0)
            except ValueError:
                continue
            if width <= 0 or height <= 0 or size <= 0:
                continue
            rows.append({
                "num": num,
                "width": width,
                "height": height,
                "title": (row.get("title") or "").strip(),
                "date": (row.get("date") or "").strip(),
                "twitterDate": (row.get("twitterDate") or "").strip(),
                "fileCreatedAt": (row.get("fileCreatedAt") or "").strip(),
            })
    return rows


def ordered(rows):
    return sorted(rows, key=lambda row: row["num"])


def date_text(row):
    if row["date"]:
        return row["date"]
    if row["twitterDate"]:
        return f"twitter date: {row['twitterDate']}"
    if row["fileCreatedAt"]:
        return f"file date: {row['fileCreatedAt']}"
    return ""


def render_figure(row):
    num = row["num"]
    title = row["title"]
    alt = f"No.{num} {title}" if title else f"No.{num}"
    caption = [f'<span class="illustNum">No.{num}</span>']
    if title:
        caption.append(f'<span class="illustTitle">{html.escape(title)}</span>')
    date = date_text(row)
    if date:
        caption.append(f'<span class="illustDate">{html.escape(date)}</span>')
    caption_html = "".join(caption)
    thumbnail = ROOT / "illusts" / "s" / f"{num}.webp"
    image_src = f"illusts/s/{num}.webp" if thumbnail.exists() else f"illusts/{num}.png"
    return (
        f'    <figure class="illustCard" id="n{num}"><a href="5.html?n={num}">'
        f'<img src="{image_src}" width="{row["width"]}" height="{row["height"]}" loading="lazy" decoding="async" alt="{html.escape(alt, quote=True)}">'
        f'</a><figcaption>{caption_html}</figcaption></figure>'
    )


def render_page(title, description, rows):
    figures = "\n".join(render_figure(row) for row in rows)
    escaped_title = html.escape(title)
    escaped_description = html.escape(description, quote=True)
    return f'''<!doctype html>
<html lang="ja">

<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escaped_title}</title>
  <meta content="{escaped_description}" genre="illust">
  <link rel="stylesheet" href="js/style.css">
  <link rel="stylesheet" href="js/illust-list.css">
</head>

<body>
  <main class="illustListPage">
    <header class="illustListHeader">
      <nav class="illustListNav" aria-label="イラストページナビゲーション">
        <a href="129.html">絵ハブ</a>
        <a href="65.html">illust archive</a>
        <a href="5.html">作品番号指定閲覧</a>
      </nav>
      <h1>{escaped_title}</h1>
      <p>{len(rows)}件。画像は遅延読み込みし、クリックすると作品番号指定閲覧ページで開きます。</p>
    </header>
    <div class="illustGrid">
{figures}
    </div>
  </main>
</body>

</html>
'''


def main():
    illustrations = read_illustrations()
    for filename, title, description, predicate in PAGES:
        rows = ordered([row for row in illustrations if predicate(row["num"])])
        output = render_page(title, description, rows)
        (ROOT / filename).write_text(output, encoding="utf-8", newline="\n")
        print(f"{filename}: {len(rows)} works")


if __name__ == "__main__":
    main()
