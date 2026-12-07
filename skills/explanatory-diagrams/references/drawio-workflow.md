# draw.io での画像の取り込み・書き出し・確認

## 既存図の再利用・引用

既存図を使う場合は出典 URL・図番号・利用条件・加工内容を明記する（CC BY 4.0 は著作者・題名・出典 URL・ライセンス名と URL・改変内容を記載）。許諾のない著作物を引用する場合は、引用部分を枠と見出しで自分の説明と明確に区別し、元の図自体は改変せず最小限の範囲にとどめる。

## 画像の埋め込み

画像は `data:image/png,<base64>` として XML に埋め込む（外部参照にしない）。

```xml
<mxCell id="shot" value=""
  style="shape=image;html=1;imageAspect=0;image=data:image/png,iVBORw0KGgoAAAANSUhEUg...;"
  vertex="1" parent="1">
  <mxGeometry x="40" y="160" width="460" height="320" as="geometry" />
</mxCell>
```

- カンマ手前に `;base64` を入れると空白描画になるため `data:image/png,<base64>` 形式を守る。
- `mxGeometry` の縦横比は元画像に合わせる。強調枠は画像セルより後ろに `fillColor=none` で重ねる。
- `-e` 埋め込み時は画像データが SVG 内に 2 重格納されるため、必要領域の切り出しや縮小でサイズと文字可読性のバランスをとる。

## 書き出し

基本形式は編集元 XML を埋め込んだ `.drawio.svg`（必要に応じて `.drawio.png` / `.drawio.pdf`、JPG は不可）。`<mxGraphModel background="#ffffff">` を指定したうえで、`draw.io -x` を**他のコマンドと連結せず単独で実行する**（サンドボックス環境での異常終了防止）。

```bash
/Applications/draw.io.app/Contents/MacOS/draw.io -x -f svg -e -b 20 --embed-svg-fonts false --theme light -o fig.drawio.svg /tmp/fig.drawio
```

- `-e`（XML 埋め込み）、`--embed-svg-fonts false`（文字の PNG 化防止）、`background="#ffffff"` と `--theme light`（ダークモード対策）はすべて必須。
- PNG は `-f png -e -s 2 -b 20 --theme light`、PDF は `-f pdf -e --crop -b 20 --theme light` で書き出す。GitHub PR 本文・Issue コメントなど添付 SVG の `<foreignObject>` 内日本語が除去される媒体へ貼る場合は、この `.drawio.png` を使う。

## 目視確認と既存図の編集

2 倍解像度の確認用 PNG を書き出し、画像読み取りツールで見た目を確認する（macOS Quick Look は端が切れるため使わない）。

```bash
/Applications/draw.io.app/Contents/MacOS/draw.io -x -f png -s 2 -b 20 --theme light -o /tmp/preview.png fig.drawio.svg
```

文字折り返し・はみ出し・線の交差・`html=1` 漏れの `<br>` や Markdown バッククォート露出・コントラスト・814px 幅での読みやすさ・元資料との一致・文章カード化していないか（文字を精読せずに形と線だけで変化が追えるか）を確認し、問題があれば直して再出力する。確認後、中間の `.drawio`・一時 PNG・切り出し PNG を削除する。

既存図の XML を取り出す場合は単独実行で `draw.io -x -f xml -o /tmp/fig.drawio fig.drawio.svg` を使う。
