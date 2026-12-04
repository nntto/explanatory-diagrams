---
name: explanatory-diagrams
description: "Explains changes and systems with diagrams: before/after comparisons, architecture, data models, where state lives, and how items map to sets. Use when asked to draw, diagram, or visualize something for a PR description, design doc, or review reply. Draws with draw.io and returns an image with its editable source embedded, so the diagram can be edited later."
---

# 図解で説明する

伝えたい関係に応じて、既存図の引用・再利用、draw.io での作図、画像生成を使い分ける。公表済みの技術については、原論文や公式資料の既存図も候補に入れる。図形や画像は、添えることで対象や関係が伝わりやすくなる場面で使う。

画像生成を行う場合は、対応するツールやスキル（imagegen など）を使う。

## 図で伝えること

対象の構造や振る舞いを、要素と関係のモデルとして描く。文章や箇条書きを箱に並べて説明するのではなく、要素の配置・囲み・矢印・線のつながりそのものから構造や違いが読み取れる図にする。同じ対象に関わる複数の関係を結び付け、読み手が全体のつながりをたどれるようにする。

## 表す対象から図形を選ぶ

| 表す対象 | 図形・ライブラリの候補 |
|---|---|
| 抽象的な概念、集合と要素 | 基本図形、コンテナ、オイラー図 |
| 時間に沿ったやり取り | UML シーケンス図 |
| 状態と遷移 | UML ステートマシン図 |
| 利用者、担当者、組織 | General の人物、UML Actor、Network、Clipart |
| テーブル、属性、キー、テーブル間の関係 | Entity Relation のテーブルと関係線 |
| クラウドサービスや配置範囲 | AWS・Google Cloud・Azure のサービスアイコンとグループ |
| ソフトウェアの役割や境界 | UML、C4 |
| 業務の手順や担当範囲 | BPMN、スイムレーン |
| 実際の画面、既存資料の図 | 画像の埋め込み（後述） |

アセットの仕様や連携方法の参照先は [references/drawio-assets.md](references/drawio-assets.md) にまとめている。

## 画像を埋め込む

draw.io は PNG などの画像を図の中に埋め込める。図形で描き直すより実物を見せたほうが速く正確に伝わる場面で使う。埋め込んだ画像の上に枠・矢印・注釈を重ねることで、実物と説明を 1 枚で対応づけられる。

| ユースケース | 図に重ねる要素 |
|---|---|
| 画面の前後比較 | 実画面を左右に並べ、変更箇所を枠で囲む |
| 画面と実装の対応 | 撮影ツール（Playwright CLI など）で対象要素を強調して撮影し、番号と対応表で要素やデータの出どころを示す |
| 外部資料の図の活用 | 論文や公式ドキュメントの図を取り込み、番号で自分たちの構成と対応づける |

次の場合はそのまま埋め込まず、図形で描くか加工してから取り込む。

- 要素と関係を抽象化して伝えたい構造は、画像ではなく図形で描く。
- 個人情報や機密情報が写る画面は、マスクしてから取り込む。
- 縮小すると文字が潰れる画像は、必要な範囲だけ切り出す。

埋め込み手順とサイズの目安は [references/drawio-workflow.md](references/drawio-workflow.md) に記載している。

## 規約・作法・サンプルの参照先

図の組み立て方、サイズ、配色、線と記号の規約は [references/drawio-style.md](references/drawio-style.md) にまとめている。

文を箱に並べず構造で描くこと、1 枚の主題を絞ること、凡例と直接ラベルの使い分けなど、図を読みやすくする作法とその根拠は [practices/README.md](practices/README.md) にある。作図前に確認する。

`samples/` の `.drawio.svg` は、このスキルで表現できるバリエーションを示すサンプルである。一覧と各サンプルの狙いは [samples/README.md](samples/README.md) にある。サンプルは、変更前後の比べ方などの「見せ方」、それを代表的なリファクタリングへ当てはめた「リファクタリングの説明」、構成図やシーケンス図などの「図の種類」に分かれている。

サンプルは固定のテンプレートではない。当てはまるものを 1 つ選んで文言を差し替えるのではなく、対象に合わせて図を組み立て、使える表現を取り入れる。たとえば変更を説明するときは、「図の種類」の記法で描き、「見せ方」の手法で変更点を示す。1 枚の図に複数のサンプルの表現を組み合わせてよい。

図中のテキストは、図を載せる文書の言語に合わせる。

画像の取り込み、既存図の再利用、書き出し、仕上がり確認は [references/drawio-workflow.md](references/drawio-workflow.md) に従う。

## サンプルを追加する

実案件の図をサンプル化するときは、業務固有の名前・PR 番号・チケット番号を一般的な表現へ置き換える。`.drawio.svg` を書き出して `samples/<pattern>/` に配置し、[samples/README.md](samples/README.md) の一覧に表現の説明と画像を追加する。
