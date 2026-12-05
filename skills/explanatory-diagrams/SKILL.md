---
name: explanatory-diagrams
description: "Explains changes and systems with diagrams: before/after comparisons, layered PR impact (shared foundation vs feature), N-1 to 1 structural convergence, architecture, data models, where state lives, and test coverage matrices. Use when asked to draw, diagram, or visualize something for a PR description, design doc, or review reply. Draws with draw.io and returns an image with its editable source embedded, so the diagram can be edited later."
---

# 図解で説明する

伝えたい関係に応じて、既存図の引用・再利用、draw.io での作図、画像生成を使い分ける。公表済みの技術については、原論文や公式資料の既存図も候補に入れる。文章・箇条書き・通常の表と同じ速さで読める内容は図にせず、空間配置によって関係や差分が速く正確に伝わる場面で図を使う。

画像生成を行う場合は、対応するツールやスキル（imagegen など）を使う。

## 図で伝えることと枚数

対象の構造や振る舞いを、要素と関係のモデルとして描く。文章や箇条書きを箱に並べるのではなく、包含（囲み）・整列・矢印の本数や向き・線種の違いそのものから構造と変化が読み取れる図にする。

- **1 つの依頼には原則 1 枚の図で答える**：たとえばリファクタリング PR なら、本番コードの依存変化とテストの差し替え境界を共通の段や列にそろえて 1 枚に収める。複数枚に分けるのは、利用者が求めた場合か、独立した複数の主題を 1 枚に載せると軸を共有できず読めなくなる場合に限る。
- **今の変更・後続予定・対象外を混ぜない**：この変更で実際に動く経路（実線）と、後続 PR で接続する予定の経路（破線＋直接ラベル）を明確に区別する。未実装の将来構想を現状の構造として描かず、単なる背景事情や作業順は本文へ逃がす。
- **構造と時系列をすり替えない**：データの包含関係、状態の置き場、依存の向きが主題なら構造図で描く。時間順のやり取りや期限が主題のときだけシーケンス図や時間軸を使う。

## 表す対象から図形と構成を選ぶ

| 表す対象 | 図形・構成の候補 |
|---|---|
| 抽象的な概念、集合と要素 | 基本図形、コンテナ、オイラー図 |
| 層の責務、共通部品と追加機能の境界 | 段積みコンテナ（共通土台を最下段の灰、追加・変更を上段の色枠）、層の縁に置く入口の箱 |
| 複数実装のずれと共通構造への収束 | 「`N−1` 個の共通構造」の集約枠と「`1` 個の独自構造」の対比 |
| 時間に沿ったやり取り | UML シーケンス図 |
| 状態と遷移 | UML ステートマシン図 |
| 利用者、担当者、組織 | General の人物、UML Actor、Network、Clipart |
| テーブル、属性、キー、テーブル間の関係 | Entity Relation のテーブルと関係線 |
| クラウドサービスや配置範囲 | AWS・Google Cloud・Azure のサービスアイコンとグループ |
| ソフトウェアの役割や境界 | UML、C4 |
| 業務の手順や担当範囲 | BPMN、スイムレーン |
| 実際の画面、既存資料の図 | 画像の埋め込み（後述） |

アセットの仕様やアイコン利用時の注意点は [references/drawio-assets.md](references/drawio-assets.md) にまとめている。

`samples/` の `.drawio.svg` は表現の引き出しであり、固定のテンプレートではない。一覧と各サンプルの狙いは [samples/README.md](samples/README.md) にある。「図の種類」の記法をベースに、「見せ方」や「リファクタリングの説明」の手法を組み合わせて対象に合った構図を組む。

## 画像を埋め込む

図形で描き直すより実物を見せたほうが速く正確に伝わる場面では、PNG 画像を図の中に埋め込み、枠・矢印・番号を重ねて 1 枚で対応づける。

| ユースケース | 図に重ねる要素 |
|---|---|
| 画面の前後比較 | 実画面の該当範囲を切り出して並べ、変更箇所を番号付きの枠で囲んで対比表と結ぶ |
| 画面と実装の対応 | 撮影ツール（Playwright CLI など）で対象要素を強調して撮影し、番号と対応表でデータの出どころを示す |
| 外部資料の図の活用 | 論文や公式ドキュメントの図を取り込み、出典を明記したうえで番号で自分たちの構成と対応づける |

次の場合はそのまま埋め込まず、図形で描くか前処理してから取り込む。

- 要素と関係を抽象化して伝えたい構造は、画像ではなく図形で描く。
- 個人情報や機密情報が写る画面は、マスクしてから取り込む。
- 画面全体を縮小すると文字が潰れる場合は、`scripts/drawio_tool.py crop-png` で必要な範囲だけを切り出す。

## 作図と検証の手順

作図前に [practices/README.md](practices/README.md)（直接ラベル、文章ではなく関係を描く、1 枚 1 主題、比較の位置揃え）と [references/drawio-style.md](references/drawio-style.md)（サイズ、コントラストを満たす配色、線と記号、基本 XML レシピ）を確認する。書き出しと画像処理の詳細は [references/drawio-workflow.md](references/drawio-workflow.md) に従う。

1. **事実と骨格を固める**：差分・コード・設計メモから要素名、個数の変化（例：`3 つ → 1 つ`）、依存の向き、設定値を裏付ける。変更前後を並べる場合は共通の段・列の座標を固定し、変わらない呼び出し元や `N−1` 個の共通実装はまとめて重複を省く。
2. **XML を組み立てる**：`<mxGraphModel background="#ffffff">` を使い、[references/drawio-style.md](references/drawio-style.md) の基本スタイルに沿って配置する。子要素を入れるコンテナには `verticalAlign=top` を指定する。画像を埋め込む場合は base64 を手書きせず、`{{IMAGE:path.png}}` プレースホルダを書いて `scripts/drawio_tool.py inject-images` で注入する。
3. **`.drawio.svg` に書き出す**：`draw.io -x -f svg -e -b 20 --embed-svg-fonts false --theme light` を**他のコマンドと連結せず単独で**実行する（サンドボックス環境での異常終了を防ぐため）。
4. **自動検査と描画目視で仕上げる**：
   - `python3 <このスキルのディレクトリ>/scripts/drawio_tool.py check <出力ファイル>` を実行し、エラー（XML 未埋め込み、白背景・light テーマ漏れ、コントラスト不足、文字や箱の重なり等）をすべて解消する。
   - `draw.io -x -f png` で一時 PNG を書き出して画像読み取りツールで目視確認し、意図しない改行・線の貫通・PR 表示幅（約 814px）での読みにくさがあれば座標や幅を直して再出力する。確認後、中間の `.drawio` と一時 PNG を削除する。
5. **言語と代替テキストをそろえる**：図中のテキストも利用者への返答も、図を載せる文書・依頼の言語に合わせる。Markdown や PR 本文向けの図では、スクリーンリーダーや画像未読込時でも要旨が伝わる代替テキスト（alt 属性）の例を添える。

## サンプルを追加する

実案件の図をサンプル化するときは、業務固有の名前・PR 番号・チケット番号を一般的な表現へ置き換える。`.drawio.svg` を書き出して `drawio_tool.py check` を通し、`samples/<pattern>/` に配置して [samples/README.md](samples/README.md)（リポジトリ管理時は英語版・簡体字中国語版の一覧とサンプルも同期）へ追加する。
