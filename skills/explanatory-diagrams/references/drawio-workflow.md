# draw.io での画像の取り込み・書き出し・確認

## 画面の操作を説明するとき

初めて画面を見る人でも、操作した場所と結果を結び付けられる範囲を選ぶ。たとえば一覧が切り替わる理由を説明するなら、切り替えに使った選択欄と、選んだ値が分かることが大切になる。一覧の違いだけを切り出すと、同じ操作を再現できない。

全体を縮めると肝心の変化が読めない場合は、全体と拡大部分を対応づける方法がある。スクリーンショットそのものに写っている事実と、後から加えた説明や完成予想を区別する。

## 画像の埋め込み

埋め込んだ画像は編集用 XML から取り出せる。機密情報は埋め込み前に画像自体から除く。上に図形を重ねたり表示範囲を狭めたりしただけでは元の情報が残る。

画像は `data:image/png,<base64>` として XML に埋め込む（外部参照にしない）。

```xml
<mxCell id="shot" value=""
  style="shape=image;html=1;imageAspect=0;image=data:image/png,iVBORw0KGgoAAAANSUhEUg...;"
  vertex="1" parent="1">
  <mxGeometry x="40" y="160" width="460" height="320" as="geometry" />
</mxCell>
```

- カンマ手前に `;base64` を入れると空白描画になるため `data:image/png,<base64>` 形式を守る。
- `mxGeometry` の縦横比は元画像に合わせる。強調枠は画像より手前に表示されるよう、XML では画像セルの後に `fillColor=none` で重ねる。
- `-e` では画像データが表示用と編集用に格納される。縮小や切り出しで容量を抑えるときも、操作の前提と結果が読めることを優先する。

## 書き出し

編集可能な `.drawio.svg` を基本とする。JPG には編集データが残らない。以下は macOS の例。環境に応じて実行ファイルと入出力パスを置き換える。サンドボックスで書き出す場合、`draw.io -x` は他のコマンドと連結せず単独で実行する。

図の XML は `<mxGraphModel background="#ffffff">` を使う。

```bash
/Applications/draw.io.app/Contents/MacOS/draw.io -x -f svg -e -b 20 --embed-svg-fonts false --theme light -o fig.drawio.svg /tmp/fig.drawio
```

- `-e` で編集データを埋め込む。`--embed-svg-fonts false` は SVG で文字の画像化を避ける設定。`--theme light` と白い背景で表示環境による色の変化を抑える。
- PNG は `-f png -e -s 2 -b 20 --theme light`、PDF は `-f pdf -e --crop -b 20 --theme light` で書き出す。GitHub PR 本文・Issue コメントなど添付 SVG の `<foreignObject>` 内日本語が除去される媒体へ貼る場合は、この `.drawio.png` を使う。

## 目視確認と図の再編集

2 倍解像度の確認用 PNG を書き出し、画像読み取りツールで見た目を確認する（macOS Quick Look は端が切れるため使わない）。

```bash
/Applications/draw.io.app/Contents/MacOS/draw.io -x -f png -s 2 -b 20 --theme light -o /tmp/preview.png fig.drawio.svg
```

実際の掲載幅（GitHub の PR 本文なら約 814 px が目安）でも確かめる。折り返しや文字の欠落、線の交差、コントラスト不足、`html=1` 漏れで露出した `<br>` などが読み取りを妨げていれば直す。

最終ファイルに編集データが残り、意図した内容で開けることを確かめてから、今回作成した中間ファイルだけを片づける。依頼された成果物や、再編集に必要な元画像は残す。

既存図の XML を取り出す場合は単独実行で `draw.io -x -f xml -o /tmp/fig.drawio fig.drawio.svg` を使う。
