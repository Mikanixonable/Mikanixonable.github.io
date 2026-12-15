# エージェント向けの指示

## 個人情報を載せない

これは公開リポジトリ。特に指示がない限り、個人情報を載せない。

- 対象は本文だけでなく、コード・コメント・設定・コミットメッセージも含む
- メールアドレス、本名、住所、ローカルのパスやユーザー名、プライベートネットワークのホスト名や IP アドレスなどを入れない
- コミット前に差分を確認する

## コミットと push

- 変更したら、特に指示がない限りコミットする。自分の変更だけを含める
- push は頼まれた時だけ (push すると本番に公開される)

## サイト構造メモ

- `_layouts/` の共通部品は `_includes/` に集約してある (`mathjax-head.html`, `site-scripts.html`)。mermaid 初期化・コードブロック装飾・音声ボタンはそこを編集する
- `md/blog.css` は `md/style.css` の `@import` + 背景色オーバーライドのみ。共通の見た目は `md/style.css` を編集する
- `json/illust.csv` は Shift_JIS。フロントでパースする時は `js/illust-gallery.js` (`IllustGallery.load`) を使う。`twitterDate` (Snowflake ID から推定した投稿日) と `fileCreatedAt` (PNG メタデータの作成日) は `py/update_illust_csv.py` で再生成できる派生データで、作品そのものの制作日とは限らない
- `3.html`, `10.html` から `15.html`, `20.html` は `py/update_illust_list_pages.py` で `json/illust.csv` から再生成する静的一覧。手動編集よりスクリプトを更新する
- 一覧用の軽量画像は `illusts/s/*.webp`。`py/update_illust_thumbs.py` で増分再生成できる
- `536.html` はサイトマップの自動版。ビルド時の `site.static_files` / `site.pages` から数字名のページを列挙し、各ページのタイトルを fetch して描く。ページを増減しても編集不要。旧版 (`1.html`, `535.html`) もリンクを残している
- ページの内容を大きく変えるときは既存ファイルを上書きせず新しい番号で作り、古いページはファイルもリンクも残す (消すのは指示があったときだけ)
- `musics/` と `photos/` はリポジトリに含まれない (ローカル保管)
