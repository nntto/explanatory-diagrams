# draw.io の体裁

シンプルな構図と落ち着いた文字組みを基本とし、色や文字の強弱は図の中で伝えたい区別だけに絞る。

## 図の組み立て

- 見出しや副題の形式に固定ルールはない。図の結論や数の変化（例：「呼び出し先を 3 つから 1 つへ集約」）が一目で伝わる表現を選ぶ。
- 要素・線・系列の意味は、対象のすぐ横に直接ラベルで書く。凡例は、同じ色・線・記号を図中で繰り返し使うとき（層別テスト表のセル区分、ER 図の多重度記号など）に意味をまとめる目的で使い、対象の近くに図中の並び順で置く。1 回しか出ない「青＝追加・橙＝削除」のような説明を上部の凡例バーに分離しない（[practices/direct-labels/README.md](../practices/direct-labels/README.md)）。
- 文字を読まなくても違いが分かるよう、配置・囲み・矢印の本数・線種で構造を表す。色だけに頼らない。
- **変更前後の位置揃え**：変更前後を左右に並べるなら同じ項目の高さを、上下に並べるなら横位置を完全にそろえる。片方にしかない項目は、もう片方の同じ位置に細かい点線の空枠（`dashPattern=2 3`）を置いて座標を保つ（[practices/spatial-alignment/README.md](../practices/spatial-alignment/README.md)）。
- **共通要素の集約と説明の重複排除**：前後で変わらない入力元・利用側や、`N` 個中 `N−1` 個で揃っている共通構造は 1 つの枠にまとめ、違いのない箱を意味ありげに複製しない。同じ対象を複数のセルに描く場合も、型や役割の説明全文は 1 か所にまとめ、他のセルには識別子と比較に必要な差分だけを残す。
- **層の積み上げと入口**：層をまたぐ PR やアーキテクチャ図では、「上の段が下の段を使う」向きで縦に積む。共通の土台（共通パッケージ・デザインシステム・共通 UI など）は最下段に無彩色（灰）で置き、この PR で追加・変更する箇所だけに色を付けると、「共通土台を広げる変更か、土台の上に業務機能を積む変更か」が 1 枚で伝わる。他層へ公開する入口が決まっている層は、層の境界線上に「入口」の箱を重ねて示す。
- **入れ子コンテナの見出し位置**：内部に子要素を配置するコンテナは必ず `verticalAlign=top`（必要に応じて `spacingTop`）を指定する。既定の `verticalAlign=middle` のままにすると、コンテナ自身のラベルが中央の子要素と重なる。

## サイズと文字の大きさ

文字の大きさより情報の正確さを優先する。必要な情報を削ったり手順を無理にまとめたりしてまで、図を小さく収めない。

GitHub の PR 本文の表示幅はデスクトップブラウザで約 814px である。幅 `W` px の図は `814 / W` 倍に縮小表示されるため、縮小時の実効文字サイズ（`fontSize × min(1, 814 / W)`）が `10px` 以上になると画像を開かなくてもそのまま読める。

| キャンバス幅の目安 | 814px 表示時の倍率 | 見出し | 区画見出し | 箱の主ラベル・本文 | 補足・コード・注記 |
|---|---|---|---|---|---|
| 960〜1120px（標準） | 0.73〜0.85 倍 | 24〜26px | 17〜18px | 15〜16px | 13〜14px |
| 1150〜1300px（横並びが広い図） | 0.63〜0.71 倍 | 26px | 18〜20px | 16px | 14〜15px |

横並びで幅が 1300px を超えて文字が小さくなる場合は、変更前後を上下 2 段（幅 1000〜1100px）に積む構図も検討する。フォントは本文に `Helvetica`（または `Hiragino Sans`）、コード・パス・型名に `Menlo, Consolas, monospace` を使うと環境差が少ない。

## 配色とコントラスト

![配色のサンプル。無彩色の基調・枠線・薄い灰・灰と、色の primary・secondary](drawio-style/palette.drawio.svg)

白地や薄い塗りに対する文字色は WCAG AA のコントラスト比 **4.5:1 以上**を満たす色を使う。枠線用の橙（`#e86b10`、白地 3.2:1）や灰（`#8a96a3` 3.0:1、`#9aa5b1` 2.5:1）をそのまま文字や `✕` 記号の色に使わない。

| 役割 | 枠線・線 (`strokeColor`) | 塗り (`fillColor`) | 文字 (`fontColor` / inline `color`) |
|---|---|---|---|
| 基調（変更なし・共通要素） | `#64717d` | `#f5f6f7` | `#263238`（本文 13.1:1）/ `#64717d`（補足 5.0:1） |
| カード・区画枠 | `#D5DCE5` | `#ffffff` | `#263238` / `#64717d` |
| primary（青：追加・変更後・主注目） | `#2154ce` | `#eff4ff` | `#2154ce`（白地 6.5:1・薄青地 5.9:1）または `#263238` |
| secondary（橙：変更前の課題・注意・比較対照） | `#e86b10` | `#fff5e8` | `#263238`（箱内の標準）、色文字が要る箇所は **`#9a3d00`**（白地 6.4:1・薄橙地 5.8:1） |
| 削除・対象外（灰） | `#8a96a3` | `#dfe3e7` / `#ffffff` | `#64717d`（`✕` 記号も `#64717d` で描く） |
| 空の点線枠（薄い灰） | `#9aa5b1` | `none` | ラベルを添える場合は `#64717d` |

- 有彩色（primary と secondary）は 1 枚につき 2 色までに抑え、最も注目してほしい箇所だけに使う。それ以外は基調色とグレーで描く。
- 1 枚の中で 1 つの色に 2 つの意味を持たせない。たとえば secondary を「解消する旧構造」に使ったら、新設した注目点を secondary で囲まない。
- AWS・Google Cloud などの公式サービスアイコンは提供元の塗りのまま使い、ラベルはアイコンの外側（`verticalLabelPosition=bottom;verticalAlign=top;`）に `#263238` で置くか、白塗りのカード内にアイコンと文字を並べる。

## 線と記号

![線と記号のサンプル。消したもの、移したもの、手順、線の種類の描き方](drawio-style/lines.drawio.svg)

| 表す意味 | 描き方 |
|---|---|
| 削除した要素 | 灰の破線（`strokeColor=#8a96a3;dashed=1;dashPattern=8 5;`）に `#64717d` の `✕` を重ねる。箱も灰の破線枠にする |
| 移動した要素 | 移動前の位置に灰の破線の箱を残し、移動先を青枠（primary）で示す |
| 片方にしかない項目（比較図） | もう片方の同じ位置に細かい点線の空枠（`strokeColor=#9aa5b1;fillColor=none;dashed=1;dashPattern=2 3;`）を置く |
| 手順・順序 | `#263238` または `#2154ce` 塗りに白文字（`#ffffff`）の番号丸（24×24px）を線の近くに置く |
| 線種の使い分け | 実線と破線の意味は図ごとに定義し、線の横に直接書く（例：実線は同期呼び出し、破線は非同期／後続 PR 接続予定） |

UML・BPMN・C4・ER のように記法が定まっている図は、その記法の矢印と記号を使い、意味を変えない。線の上にラベルを重ねるときは `labelBackgroundColor=#ffffff`（帯の上なら `#f5f6f7`）を指定し、線が文字を貫かないようにする。

## ラベルの書き方と基本 XML レシピ

- `html=1` のラベル内で `<sub>1</sub>` と書くと下付き文字になる。
- `html=1` のラベル内で `<T>` や `<order_id>` のような山括弧を文字として表示するときは、XML 上で `&amp;lt;T&amp;gt;` と二重にエスケープする（`&lt;T&gt;` だと HTML タグとみなされて表示から消える。`scripts/drawio_tool.py check` で検出できる）。

サンプルの XML を調べることなくそのまま使える基本セルの定義例を以下に示す（既存サンプルの XML を見る場合は `python3 scripts/drawio_tool.py extract-xml samples/<name>/<name>.drawio.svg` で即座に取り出せる）。

```xml
<mxfile host="Electron" agent="explanatory-diagrams">
  <diagram id="diagram-1" name="Overview">
    <mxGraphModel grid="0" page="0" background="#ffffff" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />

        <!-- 見出し（26px 太字）と副題（16px 補足色） -->
        <mxCell id="title" parent="1" vertex="1"
          value="見出し：何がどう変わるかを 1 行で示す"
          style="text;html=1;align=left;verticalAlign=middle;whiteSpace=wrap;strokeColor=none;fillColor=none;fontFamily=Helvetica;fontSize=26;fontStyle=1;fontColor=#263238;spacing=0;">
          <mxGeometry x="20" y="16" width="1000" height="36" as="geometry" />
        </mxCell>
        <mxCell id="subtitle" parent="1" vertex="1"
          value="副題：構造上の要点や個数の変化（3 つ → 1 つ）・不変条件を補う"
          style="text;html=1;align=left;verticalAlign=middle;whiteSpace=wrap;strokeColor=none;fillColor=none;fontFamily=Helvetica;fontSize=16;fontColor=#64717d;spacing=0;">
          <mxGeometry x="20" y="56" width="1000" height="26" as="geometry" />
        </mxCell>

        <!-- 子要素を入れる層の帯・グループ枠（verticalAlign=top 必須） -->
        <mxCell id="band-service" parent="1" vertex="1"
          value="サービス層"
          style="rounded=1;absoluteArcSize=1;arcSize=10;whiteSpace=wrap;html=1;fillColor=#f5f6f7;strokeColor=#D5DCE5;strokeWidth=1;verticalAlign=top;align=left;spacingLeft=14;spacingTop=10;fontFamily=Helvetica;fontSize=15;fontStyle=1;fontColor=#263238;">
          <mxGeometry x="20" y="104" width="1000" height="140" as="geometry" />
        </mxCell>

        <!-- 標準の要素箱（基調）と、この PR で追加・強調する要素箱（primary 青） -->
        <mxCell id="box-base" parent="1" vertex="1"
          value="&lt;b style=&quot;font-size:16px;color:#263238;&quot;&gt;OrderRepository&lt;/b&gt;&lt;br&gt;&lt;span style=&quot;font-size:14px;color:#64717d;&quot;&gt;注文の保存・取得&lt;/span&gt;"
          style="rounded=1;absoluteArcSize=1;arcSize=12;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#64717d;strokeWidth=1.5;fontFamily=Helvetica;fontSize=15;fontColor=#263238;">
          <mxGeometry x="160" y="144" width="220" height="68" as="geometry" />
        </mxCell>
        <mxCell id="box-added" parent="1" vertex="1"
          value="&lt;b style=&quot;font-size:16px;color:#2154ce;&quot;&gt;OrderService&lt;/b&gt;&lt;br&gt;&lt;span style=&quot;font-size:14px;color:#263238;&quot;&gt;決済・在庫引き当てを集約&lt;/span&gt;"
          style="rounded=1;absoluteArcSize=1;arcSize=12;whiteSpace=wrap;html=1;fillColor=#eff4ff;strokeColor=#2154ce;strokeWidth=2;fontFamily=Helvetica;fontSize=15;fontColor=#263238;">
          <mxGeometry x="480" y="144" width="240" height="68" as="geometry" />
        </mxCell>

        <!-- 片方にしかない項目の空の点線枠（比較図の位置揃え用） -->
        <mxCell id="slot-empty" parent="1" vertex="1" value=""
          style="rounded=1;absoluteArcSize=1;arcSize=12;whiteSpace=wrap;html=1;fillColor=none;strokeColor=#9aa5b1;strokeWidth=1.5;dashed=1;dashPattern=2 3;">
          <mxGeometry x="760" y="144" width="220" height="68" as="geometry" />
        </mxCell>

        <!-- 直角折れ線の矢印（線が文字を貫かないよう labelBackgroundColor を指定） -->
        <mxCell id="edge-call" parent="1" edge="1" source="box-added" target="box-base"
          value="保存を委譲"
          style="edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor=#2154ce;strokeWidth=2;endArrow=block;endFill=1;endSize=7;fontFamily=Helvetica;fontSize=14;fontColor=#2154ce;labelBackgroundColor=#f5f6f7;">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```
