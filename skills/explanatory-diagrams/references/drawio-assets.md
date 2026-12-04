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

デスクトップ版の CLI で書き出すと、画像パスで指定する Google Cloud の新アイコン（`img/lib/google_cloud/...`）は描画されない。Google Cloud には `mxgraph.gcp2` の図形を使う。

ローカルのサンプルには、[AWS 構成図](../samples/aws-architecture/aws-architecture.drawio.svg)、[C4 コンテナ図](../samples/c4-container/c4-container.drawio.svg)、[ER 図](../samples/er-diagram/er-diagram.drawio.svg)、[業務フロー](../samples/business-flow/business-flow.drawio.svg)がある。
