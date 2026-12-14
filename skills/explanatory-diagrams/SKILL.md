---
name: explanatory-diagrams
description: "Explains changes and systems with diagrams: before/after comparisons, layered PR impact (shared foundation vs feature), N-1 to 1 structural convergence, architecture, data models, where state lives, and test coverage matrices. Use when asked to draw, diagram, or visualize something for a PR description, design doc, or review reply. Draws with draw.io and returns an image with its editable source embedded, so the diagram can be edited later."
---

# 図解で説明する

文章・箇条書き・表より空間配置のほうが関係や差分が速く正確に伝わる場面で、draw.io の図（編集元 XML を埋め込んだ `.drawio.svg`）を作る。実画面は PNG 埋め込みも候補に入れる（画像生成が必要な場合は対応ツール・スキルを使う）。

## 基本原則

- **構造と形で語る（文章カード禁止）**：箱の中に句点（`。`）入りの説明文や要約文を並べず、ラベルは短い名詞句・動詞句にとどめる。描く前に専門用語やファイル名を外した平易な輪郭（前はどう困っていて後どうなるか）を固め、包含（囲み）・整列・矢印・画面モック・シーケンス・紙面レイアウトなど形そのものから変化が読める図にする。
- **読み手の問いに図で答える**　読み手がすでに知っていることを手がかりに、知りたいことを図から直接判断できるようにする。答えを出すために、図のあちこちから情報を拾い集めて頭の中で組み直す必要がないかを確かめる。[二つの問いで読み比べる権限表の例](practices/permission-axes/README.md)
- **今の変更・後続予定・対象外を混ぜない**：この変更で実際に動く経路（実線）と、後続予定の経路（破線＋直接ラベル）や対象外を明確に区別する。
- **図法と表現は手本から借りる**：`samples/` は固定テンプレートではなく表現の引き出し（一覧は [samples/README.md](samples/README.md)）。作法と根拠は [practices/README.md](practices/README.md)、配色・線・サイズは [references/drawio-style.md](references/drawio-style.md)、アセット仕様は [references/drawio-assets.md](references/drawio-assets.md) を参照する。

## 画像を埋め込む場面

画面の前後比較など、実物を見せたほうが正確な場面では、必要範囲だけ切り出した PNG を `data:image/png,<base64>` で埋め込み、枠・番号・対比表で結ぶ（機密情報はマスクする）。詳細は [references/drawio-workflow.md](references/drawio-workflow.md) に従う。

## 手順

1. **事実を固める**：差分・コード・資料から要素名・個数の変化・依存の向き・設定値を裏付け、構造と配置を決める。
2. **XML を組む**：`<mxGraphModel background="#ffffff">` を使う。
3. **書き出す**：`draw.io -x -f svg -e -b 20 --embed-svg-fonts false --theme light` を**他のコマンドと連結せず単独で**実行する（サンドボックス環境での異常終了防止）。GitHub PR 本文・Issue コメントなど `<foreignObject>` 内の文字が欠落する媒体へ貼る場合は、編集元 XML 埋め込み済みの 2 倍解像度 PNG（`draw.io -x -f png -e -s 2 -b 20 --theme light`）も書き出す。
4. **目視で仕上げる**：`draw.io -x -f png -s 2 -b 20 --theme light` で確認用 PNG を書き出して画像読み取りツールで確認し、重なり・改行崩れ・線の貫通・`html=1` 漏れの `<br>` やバッククォート露出・PR 表示幅（約 814px）での読みにくさ・文章カード化（精読しないと変化が分からない状態）を直して再出力する。確認後、中間の `.drawio` と一時 PNG を削除する。
5. **言語と alt テキスト**：図中の文言と返答は対象文書の言語に合わせ、Markdown/PR 向けの代替テキスト例を添える。

## サンプルを追加する

実案件を図解サンプル化する際は固有名・PR/チケット番号を一般化し、`.drawio.svg` を `samples/<pattern>/` へ置いて [samples/README.md](samples/README.md)（および多言語一覧）へ追加する。
