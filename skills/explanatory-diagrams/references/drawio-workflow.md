# draw.io での画像の取り込み・書き出し・検証

このスキルには、画像の寸法確認・切り出し・data URI 注入・XML 取り出し・体裁と重なりの自動検査を行う標準ライブラリ製 CLI（`scripts/drawio_tool.py`）を同梱している。以下の `<TOOL>` は `<このスキルのディレクトリ>/scripts/drawio_tool.py` を指す。

## 既存図の再利用

既存図を使う場合は、出典 URL・図番号やページ・利用条件・切り出しなどの加工内容を明記する。加工後も、凡例・矢印・数値条件など図の意味を支える情報との対応を保つ。

CC BY などのライセンスで公開されている図は、ライセンス条件に従ってクレジットを記載する。CC BY 4.0 であれば、著作者・題名・出典 URL・ライセンス名と URL を図の中に書き、切り出しや番号付けなどの改変を加えた旨も明記する。

利用許諾のない他者の著作物は、引用の要件を満たすと確認できる場合に限り引用として扱う。判断できない場合は許諾を得るか、自作の画面・図に差し替える。

引用時は図の中で次の条件を満たす（ただし公表済み著作物であることや説明上の必要性など、図の外の要件も別途必要になる）。

- 引用部分に「引用」と見出しを付け、枠などで自分の説明と明確に区別する。
- 図の主役を自分の説明とし、引用は説明に必要な最小限の範囲にとどめる。
- 著作者・題名・掲載日・URL を引用元として記載する。撮影した画面なら撮影日も添える。
- 引用元の図や画面自体は改変しない。番号や枠を重ねた場合は、引用者が追加した注釈であることを明記する。

※ 上記の要件は日本の著作権法における引用の考え方に沿っている。他国の法域では条件が異なる。

## 画像の埋め込み

アプリのスクリーンショット、VRT（見た目の回帰テスト）の基準画像、既存資料の図などを図の中に埋め込める。使い分けは [SKILL.md](../SKILL.md) の「画像を埋め込む」を参照する。

画像は data URI として図の XML に埋め込む。外部ファイル参照を避けることで図が 1 ファイルで完結し、共有先やリポジトリ移動時に画像が欠落しない。

### 推奨手順：`drawio_tool.py` で切り出し・data URI 注入する

base64 文字列を直接書き出すと出力トークンと時間が膨らみ、`sips` などの OS コマンドはサンドボックス内で失敗することがある。以下の手順を使うと依存ライブラリなしで確実に処理できる。

1. 元画像の寸法（必要なら特定座標のピクセル色）を調べる。

```bash
python3 <TOOL> image-info input/orders.png --sample 120,84
```

2. 必要な範囲だけを切り出し、Retina 等の大きすぎる画像は適度な幅へ縮小する（`--display-width` を渡すと図中に置く縦横比固定の `mxGeometry` 寸法も出力される）。

```bash
python3 <TOOL> crop-png input/orders.png -o /tmp/orders_crop.png --rect 0,80,1200,420 --scale-max-width 960 --display-width 460
```

3. `.drawio` XML には base64 ではなく `{{IMAGE:...}}` プレースホルダを書く（`height="0"` にしておくと注入時に元画像の縦横比から自動で高さが入る）。

```xml
<mxCell id="shot" value=""
  style="shape=image;html=1;imageAspect=0;image={{IMAGE:/tmp/orders_crop.png}};"
  vertex="1" parent="1">
  <mxGeometry x="40" y="160" width="460" height="0" as="geometry" />
</mxCell>
```

4. `inject-images` で `data:image/png,<base64>` を注入した `.drawio` を生成する。

```bash
python3 <TOOL> inject-images /tmp/raw.drawio -o /tmp/fig.drawio
```

### data URI の仕様と注意点

- draw.io の画像スタイルは `image=data:image/png,<base64>` の形式をとる。カンマの手前に `;base64` を入れて `data:image/png;base64,...` と書くと、エラーを出さず空白のまま描画される（`drawio_tool.py check` で検出できる）。
- 強調したい範囲には、画像セルの後ろ（XML の下側＝前面）に `fillColor=none` の枠セルを重ねる。
- `.drawio.svg` に `-e` で編集元 XML を埋め込むと、画像データは表示用 `<image>` と編集用 `content` 属性の 2 か所に格納されるため、ファイルサイズが元 PNG の約 2.7 倍になる。全画面のまま埋め込まず、見せたい領域の切り出しと `--scale-max-width` で数百 KB 以内に抑えつつ文字が潰れない解像度を保つ。
- 画面の前後比較のサンプルは [samples/design-before-after](../samples/design-before-after/design-before-after.drawio.svg) にある。
- 画面要素そのものを強調して撮りたい場合は Playwright CLI の `highlight` や要素単位の `screenshot` を使い、図側では番号と説明だけを重ねる。

## 書き出し

図は編集元の XML を埋め込んだ画像 1 ファイルとして出力する。表示用の画像と編集用の `.drawio` ファイルを別々に残さない。基本は SVG（`.drawio.svg`）を使う。

| 形式 | 拡張子 | 編集元の埋め込み | 用途 |
|---|---|---|---|
| SVG | `.drawio.svg` | 可 | 基本形式。拡大してもにじまない |
| PNG | `.drawio.png` | 可 | SVG を貼れない媒体に使うとき |
| PDF | `.drawio.pdf` | 可 | 文書に添付するとき・印刷するとき |
| JPG | `.jpg` | 不可 | 編集元を残せないため使わない |

書き出す前に、XML の `<mxGraphModel>` に `background="#ffffff"` が指定されていることを確認する。

draw.io デスクトップ版で XML から `.drawio.svg` を書き出す（実行ファイルの場所は macOS 標準パス。別環境のパスは `python3 <TOOL> find-drawio` で確認できる）。

**重要（サンドボックス対応）**：Claude Code・Codex・Antigravity などのサンドボックス環境では、`draw.io -x` のコマンドを `&&`・`;`・パイプ（`|`）・改行で他のコマンドと連結せず、**必ず単独のコマンドとして実行する**。連結するとサンドボックス除外ルールが適用されず異常終了する。

```bash
/Applications/draw.io.app/Contents/MacOS/draw.io -x -f svg -e -b 20 --embed-svg-fonts false --theme light -o fig.drawio.svg /tmp/fig.drawio
```

- `-e`：編集元の XML を埋め込む必須オプション。省略すると再編集できない通常の画像になる。
- `-b 20`：周囲の余白（px）。
- `--embed-svg-fonts false`：必須。省略すると文字ラベルが PNG として埋め込まれファイルサイズが十数倍に膨らむ。
- `background="#ffffff"` と `--theme light` は両方必須。片方でも欠けるとダークモード閲覧時に文字が背景に沈むか、`light-dark()` で意図しない色に反転する。

PNG・PDF で納品する場合は次のように単独実行で書き出す。

```bash
/Applications/draw.io.app/Contents/MacOS/draw.io -x -f png -e -s 2 -b 20 --theme light -o fig.drawio.png /tmp/fig.drawio
```

```bash
/Applications/draw.io.app/Contents/MacOS/draw.io -x -f pdf -e --crop -b 20 --theme light -o fig.drawio.pdf /tmp/fig.drawio
```

## 検査と目視確認

書き出し後は、**自動検査**と**レンダリング画像の目視確認**の両方を通す（サンドボックス内ではブラウザ起動がブロックされるため、一時 PNG に書き出して画像読み取りツールで確認する。macOS の Quick Look は端が切れるため使わない）。

1. `drawio_tool.py check` でフォーマット・白背景・コントラスト・文字や箱の重なり・矢印の貫通を検査する。

```bash
python3 <TOOL> check fig.drawio.svg
```

2. 2 倍解像度の確認用 PNG を書き出し、エージェントの画像読み取りツール（`Read` / `read_file` など）で開いて見た目を確認する。

```bash
/Applications/draw.io.app/Contents/MacOS/draw.io -x -f png -s 2 -b 20 --theme light -o /tmp/preview.png fig.drawio.svg
```

目視では次の点を確認し、問題があれば XML を修正して再出力する。

- 意図しない文字の折り返し、箱からの文字はみ出し、矢印とラベルの交差、余白の偏りがないか。
- GitHub PR 本文の表示幅（約 814px）に縮小されたときも主ラベルと構造が追えるか。
- 差分の個数・矢印の向き・設定値が元資料と一致し、文章カードの羅列ではなく配置・囲み・線で構造が表現されているか。

確認が終わったら、一時ファイル（`/tmp/raw.drawio`、`/tmp/fig.drawio`、`/tmp/preview.png`、切り出し PNG など）を削除し、成果物の `.drawio.svg`（または指定形式）だけを残す。

## 既存の `.drawio.svg` / `.drawio.png` を編集する

既存の図やサンプルの XML を取り出すときは、`drawio_tool.py extract-xml` を使う（Electron を起動せず数ミリ秒で完了し、サンドボックス内でもそのまま動く）。

```bash
python3 <TOOL> extract-xml fig.drawio.svg -o /tmp/fig.drawio
```

`/tmp/fig.drawio` を編集したあと、上記の書き出しコマンドと `check`・目視確認を実行して `fig.drawio.svg` を更新する。

数値から決まる境界や探索経路などを描く場合は、図が示す条件と結果を原典や計算で検証する。裏付けが取れない主張は根拠のある範囲へ直すか、図から外す。
