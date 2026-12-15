---
layout: top
title: 月面植物園
date: 2023-10-07 00:00:00
image: ./logo.png
categories: main
---



### ミクボタン（音が鳴ります）

<div class="mikuButton">
<button onclick="btn('./musics/1.mp3', this)">ミクボタン</button>
<button onclick="btn('./musics/2.mp3', this)">ねう</button>
<button class="poland" onclick="btn('./musics/3.mp3', this)">Mazurek Dąbrowskiego</button>
<button onclick="btn('./musics/4.mp3', this)">ねこーっ</button>
<button onclick="btn('./musics/5.mp3', this)">ねこねこ</button>
<button onclick="btn('./musics/6.mp3', this)">にゃう</button>
<button onclick="btn('./musics/7.mp3', this)">ぬい~</button>
<button onclick="btn('./musics/21.mp3', this)">JR-SH3-3(旧東京駅)</button>
<button onclick="btn('./musics/82.mp3', this)">water crown(旧目黒駅)</button>
<button onclick="btn('./musics/83.mp3', this)">JRE-IKST-010-01(山手線)</button>
<button onclick="btn('./musics/84_1.mp3', this)">JRE-IKST-007-02(京浜東北線)</button>
<button onclick="btn('./musics/85.mp3', this)">レイボタン(イタリア)</button>
</div>

### 音楽再生コーナー

<div class="musicButton">
<button onclick="btn('./musics/11.mp3', this)">きのこの森での記録</button>
<button onclick="btn('./musics/22.mp3', this)">恒星間播種船のテーマ</button>
<button onclick="btn('./musics/19.mp3', this)">時計台</button>
</div>

<div class="musicButton">
<button onclick="btn('./musics/8.mp3', this)">pikopiko tune</button>
<button onclick="btn('./musics/9.mp3', this)">人のいない美術館</button>
<button onclick="btn('./musics/10.mp3', this)">warabimochi</button>
<button onclick="btn('./musics/12.mp3', this)">game music 1</button>
<button onclick="btn('./musics/13.mp3', this)">雨</button>
<button onclick="btn('./musics/14.mp3', this)">土曜日のテーマ</button>
<button onclick="btn('./musics/15.mp3', this)">piano matrix</button>
<button onclick="btn('./musics/16.mp3', this)">piano matrix2</button>
<button onclick="btn('./musics/17.mp3', this)">Tetete</button>
<button onclick="btn('./musics/18.mp3', this)">台風のうた</button>
<button onclick="btn('./musics/20.mp3', this)">対流圏</button>
</div>

ミクボタンの流用。このボタンのJavaScriptは[ここ](https://mikanixonable.hatenablog.com/entry/2023/10/08/171856)にある、ほとんど全部ChatGPTに書いてもらった

[他の音楽](145)

### Random Gallery(クリックで詳細に飛びます)

<style>
  /* モノトーンのカード。高さは画面に収まる範囲で固定し、画像は contain。操作板は画像の下に重ならないよう余白を取る */
  .randomGallery {
    position: relative;
    height: min(72dvh, 560px);
    min-height: 320px;
    overflow: hidden;
    background: #0d0d0d;
    color: #ececec;
    border-radius: 18px;
    --pb: 0px;
  }

  .randomGallery #randomgLink {
    position: absolute;
    inset: 0 0 var(--pb) 0;
  }

  .randomGallery #randomgImage {
    display: block;
    width: 100%;
    height: 100%;
    max-width: none;
    margin: 0;
    object-fit: contain;
  }

  .randomGallery img[hidden] {
    display: none;
  }

  .randomGalleryBar {
    position: absolute;
    left: 0;
    right: 0;
    bottom: 0;
    display: grid;
    gap: 8px;
    margin: 10px;
    padding: 10px;
    background: rgba(22, 22, 26, .58);
    border: 1px solid rgba(255, 255, 255, .14);
    border-radius: 22px;
    -webkit-backdrop-filter: blur(28px) saturate(160%);
    backdrop-filter: blur(28px) saturate(160%);
  }

  .randomGalleryRow {
    display: flex;
    align-items: center;
    gap: 8px;
    min-width: 0;
  }

  #randomgMeta {
    flex: 1;
    min-width: 0;
    margin: 0;
    overflow: hidden;
    color: #a1a1a8;
    font-size: 13px;
    text-overflow: ellipsis;
    white-space: nowrap;
  }

  #randomgMeta b {
    color: #ececec;
    font-weight: 600;
  }

  #randomgTags {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
  }

  #randomgTags:empty {
    display: none;
  }

  .randomGalleryTag {
    max-width: 100%;
    overflow: hidden;
    padding: 4px 11px;
    color: #ececec;
    font-size: 13px;
    text-decoration: none;
    text-overflow: ellipsis;
    white-space: nowrap;
    background: rgba(255, 255, 255, .1);
    border-radius: 999px;
  }

  #randomgNext {
    flex: none;
    padding: 10px 20px;
    color: #0d0d0d;
    font: inherit;
    font-size: 15px;
    background: #ececec;
    border: 0;
    border-radius: 999px;
    cursor: pointer;
  }
</style>

<div id="randomg" class="randomGallery">
  <a id="randomgLink" href="./5.html">
    <img id="randomgImage" alt="" decoding="async" loading="lazy" hidden>
  </a>
  <div id="randomgBar" class="randomGalleryBar">
    <div id="randomgTags"></div>
    <div class="randomGalleryRow">
      <p id="randomgMeta">作品データを読み込んでいます</p>
      <button id="randomgNext" type="button">ランダム</button>
    </div>
  </div>
</div>
<noscript><p><a href="./5.html">イラストランダム表示</a>はJavaScriptで動作します</p></noscript>
<script src="./js/illust-gallery.js"></script>
<script>
(function () {
  const image = document.getElementById("randomgImage");
  const link = document.getElementById("randomgLink");
  const meta = document.getElementById("randomgMeta");
  const gallery = document.getElementById("randomg");
  const bar = document.getElementById("randomgBar");
  const tagsBox = document.getElementById("randomgTags");
  const nextButton = document.getElementById("randomgNext");
  let illustrations = [];
  let current = null;
  const missing = new Set();

  function availableItems() {
    return IllustGallery.filterByTag(illustrations, "", missing);
  }

  function fitImage() {
    gallery.style.setProperty("--pb", `${bar.offsetHeight + 20}px`);
  }
  new ResizeObserver(fitImage).observe(bar);

  function render(item) {
    current = item;
    link.href = `./5.html?n=${encodeURIComponent(item.numText)}`;
    image.hidden = false;
    image.src = IllustGallery.imagePath(item, "./illusts/");
    image.alt = item.title ? `No.${item.numText} ${item.title}` : `No.${item.numText}`;

    meta.replaceChildren();
    const no = document.createElement("b");
    no.textContent = `No.${item.numText}`;
    meta.append(no, item.title ? ` ${item.title}` : "");
    tagsBox.replaceChildren(...item.tags.map((tag) => {
      const tagLink = document.createElement("a");
      tagLink.className = "randomGalleryTag";
      tagLink.href = `./tag.html?tag=${encodeURIComponent(tag)}`;
      tagLink.textContent = `#${tag}`;
      return tagLink;
    }));
    fitImage();
  }

  function renderChoice() {
    const candidates = availableItems();
    const selected = IllustGallery.chooseRandom(candidates, current && current.num);
    if (!selected) {
      current = null;
      image.hidden = true;
      tagsBox.replaceChildren();
      meta.textContent = "作品がありません";
      return;
    }
    render(selected);
  }

  image.addEventListener("error", () => {
    if (!current) return;
    missing.add(current.num);
    renderChoice();
  });
  nextButton.addEventListener("click", renderChoice);

  IllustGallery.load("./json/illust.csv").then((items) => {
    illustrations = items.filter((item) => IllustGallery.hasImage(item) && item.num > 0);
    renderChoice();
  }).catch((error) => {
    console.error("作品データの読み込みエラー:", error);
    meta.textContent = "作品データを読み込めませんでした";
  });
})();
</script>

## コンテンツ
### About
[みかぶるについて](143)　自己紹介のような文章
[このサイトについて](37)　サイト史

### function
[ページ一覧](535)　すべてのページとその新しさ加減が見れる
[ロビー](144)　とりあえずいろいろのリンクはここにまとめてある
<a href="./534.html">バイブコ新世代カルテル</a>　単一リポジトリのバイブコーディング製Webツール、インターフェース実験、ゲーム

### 創作
[絵](129)　pixivの方が見やすい
[音楽](145)　再生ボタンが並ぶ
[人工言語](128)　記事はmigdalにもある。ehtaplenチートシートや日本の人工言語関連リンクリストがある
[フォント](165)
[写真](154)
[小説](146)　kakuyomuの抜粋
[架空世界](166)　未整備
[SNS一覧](132)　トップページ上部に載せきれない網羅的な各サービスへのリンク


## サイト構造
実際はもっと大量のページがある

~~~mermaid
graph TD;
  D[(ページ一覧)]
  click D "1"
  D .- pages

  G{{GitHubRepository}}
  click G "https://github.com/Mikanixonable/Mikanixonable.github.io"

  G .- D

  subgraph pages;
  direction LR
    subgraph function;
    direction LR
    I((ホーム))
    L{144\nロビー}
    click L "144"
    R[159\nラウンジ]
    click R "159"
    A[160\nアトリウム]
    click A "160"
  end

    E[129\n絵]
    click E "129"
    S[154\n写真]
    click S "154"
    M[145\n音楽]
    click M "145"
    N[146\n小説]
    click N "146"
    Con[128\n人工言語]
    click Con "128"

    E --- E1
      E1[5\n作品番号表示]
      click E1 "5"
    E ---E163
      E163[163\n赤の部屋]
      click E163 "163"
    E ---E164
      E164[164\n青の部屋]
      click E164 "164"
    
    S --- S1
    S1[155\n駅構造情報]
    click S1 "155"


    I---R
    I---L
    I---A

    L---E
    L---S
    L---M
    L---N
    L---F
    L---Con
    F[165\nフォント]
    click F "165"
    F---F1[4\nシリーズ一覧]
    click F1 "4"
    F---F2[18\nデモページ]
    click F2 "18"
  end
~~~


## Now Listening
![Alt text](https://spotify-recently-played-readme.vercel.app/api?user=cjsdijim4zllci0624b1wbak2)
powerd by Spotify Recently Played README Generator

[みかぶるspottify](https://open.spotify.com/user/cjsdijim4zllci0624b1wbak2)

## GitHubの芝生
![](https://ghchart.rshah.org/mikanixonable)
powerd by GitHub Chart API
[GitHub](https://github.com/Mikanixonable)

## バナー
<a href=""><img src="https://mikanixonable.github.io/banner.png" width="200" height="40" alt="月面植物園" /></a>  
画像: https://mikanixonable.github.io/banner.png  

タグ: &lt;a href="">&lt;img src="https://mikanixonable.github.io/banner.png" width="200" height="40" alt="月面植物園" />&lt;/a>

このサイトはリンク自由です

## 相互リンク
<a href="https://licjar.xyz"><img src="https://licjar.xyz/images/banner.svg" width=200 height=40 /></a>
[notolitary](https://notolyte.github.io/)
<a href="https://ideoaves.github.io"><img src="https://ideoaves.github.io/img/banner.png" width="200" height="40" alt="ideoaves" /></a>
<a href="https://enden.moe/"><img src="https://enden.moe/banner/enden-moe-banner.webp" alt="enden.moe" width="200" height="40"></a>
[点々公社](https://h6i.org/)
[ふぁぼんのホームページ](https://fabon.info)
[SnO2WMaN.net](https://sno2wman.net/)
<a href="https://kaeru2193.net"><img src="https://kaeru2193.net/banner.png" width="200" height="40" alt="之機堂" /></a>
<a href="https://gradierwerk.github.io" class="linkimage"><img src="https://gradierwerk.github.io/banner.png" width="200"></a>

[相互リンク](135)
[まだ相互ではないリンク](142)

↓ネットワークグラフ([詳細図](180))

~~~mermaid
graph TD;
A{Mikanixonable.github.io}
click A Mikanixonable.github.io
  A <--> I
  A <-----> H
  A <-----> F
  A <----> S
  A <----> No


No((notolyte.github.io))
click No "https://notolyte.github.io/"
  

I((ideoaves.github.io))
click I "https://ideoaves.github.io"



F((fabon.info))
click F "https://fabon.info"

  F <--> sueakiyama.github.io

  F <----------------> S
  F <--> charlotteace.github.io
  F <-----> taisa.site
  click taisa.site "https://taisa.site"

    taisa.site <----> hakariuri.blog
    click hakariuri.blog "https://hakariuri.blog"
      hakariuri.blog <--> tommytestpage.ie-yasu.com

    taisa.site <---> tommytestpage.ie-yasu.com
    click tommytestpage.ie-yasu.com "https://tommytestpage.ie-yasu.com"

  F <---> tommytestpage.ie-yasu.com
  F <---> gitdmnt.github.io

H((haxibami.net))
click H "https://haxibami.net"

    H <--> F
    H <--> S
    H <--> N

    H <--> fuku.day
    click fuku.day "https://fuku.day"

    H <--> donabe8898.dev
    click donabe8898.dev "https://donabe8898.dev"
    H <---> Y

    H <--> charlotteace.github.io
    click charlotteace.github.io "https://charlotteace.github.io/"

      charlotteace.github.io <--> sueakiyama.github.io
      click sueakiyama.github.io "https://sueakiyama.github.io/"

       sueakiyama.github.io <--> comphand.pages.dev
       click comphand.pages.dev "https://comphand.pages.dev/"

      charlotteace.github.io <--> gitdmnt.github.io
      click gitdmnt.github.io "https://gitdmnt.github.io/"
      
 

S((sno2wman.net))
click S "https://sno2wman.net"
    S <---> N
    S <----> okkaradon.com
    S <-----> fuku.day

    S <--> shigu.jp
    click shigu.jp "https://shigu.jp"
      shigu.jp <--> D

    S <-->  rz7.dev
    click rz7.dev "https://rz7.dev"
      rz7.dev <--> shigu.jp
      rz7.dev <---> blog.gattxxa.org
      rz7.dev <----> laynor.me

    S <------> D

        blog.gattxxa.org <--> D
        click blog.gattxxa.org "https://blog.gattxxa.org"

        blog.gattxxa.org <--> shigu.jp
        
        click laynor.me "https://laynor.me"
      
    S <--> uynet.work
    click uynet.work "https://uynet.work/"

      uynet.work <--> owarino.xyz
      click owarino.xyz "https://owarino.xyz/"

    S <--------> ryota-ka.me
    click ryota-ka.me "https://ryota-ka.me"

    S <------> gfngfn.github.io
    click gfngfn.github.io "https://gfngfn.github.io/ja/"

    S <------> xeiaso.net
    click xeiaso.net "https://xeiaso.net"
    S <------> rinsuki.net
    click rinsuki.net "https://rinsuki.net"


D[dekameshi.com]
click D "https://dekameshi.com"

  D <--> laynor.me

  D <------> rinsuki.net

  D <----> kewiihai.com
  click kewiihai.com "https://kewiihai.com"

  D <-----> do.un0.me
  click do.un0.me "https://do.un0.me"

  D <------> okkaradon.com
  click okkaradon.com "https://okkaradon.com"
    okkaradon.com <--> do.un0.me
    okkaradon.com <--> rz7.dev
    okkaradon.com <--> shigu.jp
    okkaradon.com <--> laynor.me

  D <---------> rz7.dev

N[not-miso-inside.netlify.app]
click N "https://not-miso-inside.netlify.app"

Y[yude.jp]
click Y "https://yude.jp"
    rz7.dev <--------> Y

~~~



## 萌え萌えアクセスカウンター
![](https://count.getloli.com/get/@:mikanixonable)
2023-10-27設置
