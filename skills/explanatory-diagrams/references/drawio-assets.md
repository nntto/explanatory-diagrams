# draw.io のアセット資料

図形の仕様や連携方法については、以下の公式資料を参照できる。

| 目的 | 公式資料 |
|---|---|
| 図形を検索し、スタイルとサイズを調べる | [MCP の search_shapes](https://github.com/jgraph/drawio-mcp/blob/main/mcp-tool-server/README.md#search_shapes) |
| XML の図形・親子構造・接続線を確認する | [AI 向け Style Reference](https://www.drawio.com/docs/reference/diagram-generation/style-reference/)、[共通 XML reference](https://github.com/jgraph/drawio-mcp/blob/main/shared/xml-reference.md) |
| ER テーブルを描く | [テーブルの説明](https://www.drawio.com/docs/diagram-types/entity-relationship-tables/)、[パレット定義](https://github.com/jgraph/drawio/blob/dev/src/main/webapp/js/diagramly/sidebar/Sidebar-ER.js) |
| 追加アイコンや画像の外部参照を使う | [追加アイコンの説明](https://www.drawio.com/docs/manual/shapes/extra-icon-sets/) |
| 既存図を画像として取り込む・切り出す | [画像の挿入](https://www.drawio.com/docs/manual/insert/add-images/)、[画像の切り出し](https://www.drawio.com/docs/manual/insert/image-crop/) |
| MCP や公式スキルと連携する | [公式 MCP](https://www.drawio.com/docs/manual/generate/drawio-mcp-server/)、[公式スキル](https://github.com/jgraph/drawio-mcp/blob/main/plugins/codex/drawio/skills/drawio/SKILL.md) |

## クラウド・外部アイコンを使うときの注意

- **Google Cloud**：デスクトップ版の CLI で書き出すと、画像パスで指定する新アイコン（`img/lib/google_cloud/...`）は描画されない。Google Cloud には `mxgraph.gcp2` の図形を使う。
- **AWS（`mxgraph.aws4`）のアイコンとラベル**：`shape=mxgraph.aws4.resourceIcon` や `shape=mxgraph.aws4.user` に直接 `value` を入れるときは、必ず `verticalLabelPosition=bottom;verticalAlign=top;labelBackgroundColor=#ffffff;fontColor=#263238;` を指定してアイコンの外側にラベルを出す（省略すると濃い塗りのアイコン上に暗い文字が重なって読めなくなる）。または白塗りの角丸カードの中にアイコン（`value=""`）とテキストセルを並べて配置する（[AWS 構成図サンプル](../samples/aws-architecture/aws-architecture.drawio.svg) の形式）。
- **AWS グループ枠の見出し色**：`shape=mxgraph.aws4.group` には `verticalAlign=top;align=left;spacingLeft=36;` を指定し、枠線の色より濃い文字色（例：Region は枠 `#00A4A6` に対し文字 `#006B6E`、VPC は枠 `#8C4FFF` に対し文字 `#5A30B5`、AZ は枠 `#147EBA` に対し文字 `#0E5F8F`）を使うと白地とのコントラスト比 4.5:1 以上を保てる。

ローカルのサンプルには、[AWS 構成図](../samples/aws-architecture/aws-architecture.drawio.svg)、[C4 コンテナ図](../samples/c4-container/c4-container.drawio.svg)、[ER 図](../samples/er-diagram/er-diagram.drawio.svg)、[業務フロー](../samples/business-flow/business-flow.drawio.svg)、[共通部品と業務機能の層積み図](../samples/layer-stack-pr/layer-stack-pr.drawio.svg)がある。
