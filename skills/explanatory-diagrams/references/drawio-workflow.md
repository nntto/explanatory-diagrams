# draw.io での画像の取り込み・書き出し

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

```xml
<mxCell id="shot" value=""
  style="shape=image;html=1;imageAspect=0;image=data:image/png,iVBORw0KGgoAAAANSUhEUg..."
  vertex="1" parent="1">
  <mxGeometry x="80" y="200" width="320" height="380" as="geometry" />
</mxCell>
```

data URI は PNG から生成する。

```bash
python3 -c 'import base64,sys; print("data:image/png," + base64.b64encode(open(sys.argv[1],"rb").read()).decode())' shot.png
```

- `image=data:image/png,` の後ろに base64 文字列を続ける。draw.io はカンマ以降を base64 として解釈するため、`data:image/png;base64,` と書くとエラーを出さず空白のまま描画される。
- `mxGeometry` の `width` と `height` は元画像の縦横比に合わせる。`imageAspect=0` を指定すると指定寸法どおりに描画される。
- 強調したい範囲には、画像の上に `fillColor=none` の矩形を重ねる。XML で後ろに記述したセルほど前面に描画される。
- base64 化するとファイルサイズは元の約 1.33 倍になる。数百 KB 程度までは実用上問題ないが、大きい画像は縮小するか必要範囲だけ切り出してから埋め込む。
- 書き出した図でスクリーンショット内の文字が読めるか確認する。縮小しすぎると文字が潰れる。

画面の前後比較のサンプルは [samples/design-before-after](../samples/design-before-after/design-before-after.drawio.svg) にある。

他者の画面や資料を取り込む場合は、既存図の再利用と同様に出典と利用条件を残す。

- 画面要素を強調したいときは、撮影ツールの機能で撮影時に強調する（Playwright CLI なら `highlight`）。図側では番号と説明だけを重ねる。
- Web ページ上の図を取り込むときは、図の要素だけを撮影する（Playwright CLI なら `screenshot <要素>`）。文字が潰れない解像度で撮影し、出典 URL と撮影日を残す。

## 書き出し

図は編集元の XML を埋め込んだ画像 1 ファイルとして出力する。表示用の画像と編集用の `.drawio` ファイルを別々に残さない。基本は SVG（`.drawio.svg`）を使う。

| 形式 | 拡張子 | 編集元の埋め込み | 用途 |
|---|---|---|---|
| SVG | `.drawio.svg` | 可 | 基本形式。拡大してもにじまない |
| PNG | `.drawio.png` | 可 | SVG を貼れない媒体に使うとき |
| PDF | `.drawio.pdf` | 可 | 文書に添付するとき・印刷するとき |
| JPG | `.jpg` | 不可 | 編集元を残せないため使わない |

- 編集元 XML が埋め込まれるのは、書き出し時に `-e` を指定した場合に限る。省略すると通常の画像になる。
- `-e` で埋め込んだ SVG・PNG・PDF は、いずれも同じコマンドで XML を取り出せる（下の「`.drawio.svg` を編集する」を参照。3 形式すべてで確認済み）。

書き出す前に、XML の `<mxGraphModel>` に `background="#ffffff"` を追加する（他の属性はそのまま残す）。サンプルから取り出した XML には最初から含まれている。

```xml
<mxGraphModel background="#ffffff" ...>
```

draw.io デスクトップ版で XML から `.drawio.svg` を書き出す。以下は macOS の例であり、他 OS では実行ファイルのパスを置き換える（他 OS では未検証）。

```bash
/Applications/draw.io.app/Contents/MacOS/draw.io -x -f svg -e -b 20 --embed-svg-fonts false --theme light -o fig.drawio.svg fig.drawio
```

- `-e`：編集元の XML を SVG へ埋め込む。この SVG を draw.io で開けばそのまま再編集でき、1 ファイルで表示と編集元を兼ねる。
- `-b`：余白（px）。
- `--embed-svg-fonts false`：必須。省略すると draw.io が文字ラベルを 1 つずつ PNG 画像として埋め込むためファイルサイズが膨らむ（サンプル 1 枚での実測：指定時 71KB、未指定時 1.1MB）。
- 白背景（`background="#ffffff"`）と `--theme light` は両方指定する。
  - 白背景がないと背景が透明になり、GitHub のダークモードで暗い背景に暗い文字が乗って読めなくなる。
  - `--theme light` がないと色が `light-dark()` で閲覧者のテーマに応じて変わり、意図した配色で表示されない。
- 拡張子は `.drawio.svg` とし、編集元を含む SVG であることを明示する。
- サイズの目安は [drawio-style.md](drawio-style.md) の「サイズ」を参照する。
- 書き出した図をブラウザで開き、文字と線の読みやすさ、説明対象との対応・個数・関係の正確さ、文章を箱に並べただけにならず配置・囲み・線から構造が読み取れることを確認する。macOS の Quick Look は図の端が切れて表示されるため、確認には使わない。
- XML の `fig.drawio` は中間ファイルのため、書き出し後は削除する。

PNG・PDF は次のように書き出す。白背景と `--theme light` の指定は SVG と同じ。

```bash
/Applications/draw.io.app/Contents/MacOS/draw.io -x -f png -e -s 2 -b 20 --theme light -o fig.drawio.png fig.drawio
/Applications/draw.io.app/Contents/MacOS/draw.io -x -f pdf -e --crop -b 20 --theme light -o fig.drawio.pdf fig.drawio
```

- PNG の `-s 2` は 2 倍解像度で書き出す指定。拡大してもにじみにくい。
- PDF の `--crop` はページを図のサイズに切り詰める指定。省略するとレターサイズ（612×792pt）のページに配置される。

## `.drawio.svg` を編集する

既存の図を XML で編集するときは、`.drawio.svg` から XML を取り出し、編集後に `.drawio.svg` へ書き出し直す。サンプルの XML を参照するときも同じコマンドを使う。

```bash
/Applications/draw.io.app/Contents/MacOS/draw.io -x -f xml -o fig.drawio fig.drawio.svg
# fig.drawio を編集する
/Applications/draw.io.app/Contents/MacOS/draw.io -x -f svg -e -b 20 --embed-svg-fonts false --theme light -o fig.drawio.svg fig.drawio
```

PNG や PDF も、`fig.drawio.svg` を `fig.drawio.png` / `fig.drawio.pdf` に置き換えれば同じコマンドで XML を取り出せる。

取り出した XML は属性の並びや `x="0"` の省略など表記が多少変わることがあるが、図の内容には影響しない。

数値から決まる境界や探索経路などを描く場合は、図が示す条件と結果を原典や計算で検証する。裏付けが取れない主張は根拠のある範囲へ直すか、図から外す。
