# explanatory-diagrams ベンチマーク変更履歴（CHANGELOG）

スキル本体やサンプルの改訂ごとに、同じ 3 ケースでの出力品質・所要時間・費用・ツール呼び出し回数の推移を記録する。

- 最新の 9 モデル公開出力一覧：[README.md](README.md)

## 同じプロンプトでの歴代出力を見比べる

1 プロンプトごとに、歴代マイルストーンの出力図をフル幅で縦に並べて比較できるページを分けている（`publish` で上書きされる `outputs/` とは別に [`history/`](history/) へ保存）。

| ケース（同じ依頼文） | 題材 | 歴代比較ページ |
|---|---|---|
| `aws-infra-change` | 商品画像の保存・配信を EFS から S3＋CloudFront へ移行する AWS 構成図 | [歴代出力を比較する](history/aws-infra-change.md) |
| `design-token-change` | 管理画面の状態色（成功・警告・エラー）変更の画面比較＋トークン表 | [歴代出力を比較する](history/design-token-change.md) |
| `refactor-dependency-inversion` | 出荷処理から外部 SDK 3 種の直接依存を外すリファクタリング前後比較 | [歴代出力を比較する](history/refactor-dependency-inversion.md) |

---

## 2026-12-06 — 手本サンプル・リファレンス図の改善（PR #30）

- **commit**：`6e4d3b3` / **スキル指紋**：`d2a646bee987`
- **変更内容**（規約の文章は増やさず、モデルが参照する図の手本側のみ改善）：
  - `references/drawio-style/palette.drawio.svg`：基本カードの枠線を仕様どおり `#64717d` へ統一し、淡色スウォッチに `#8a96a3` 枠を付与。
  - `practices/spatial-alignment/spatial-alignment.drawio.svg`：空き枠と重なっていたバイパス注記ラベルを白地の余白帯へ移動。
  - 6 サンプル（`layer-stack-pr` / `refactor-align-outlier` / `before-after-code-layers` / `refactor-remove-duplicate` / `api-before-after` / `test-items-by-layer`）を `ja` / `en` / `zh-CN` すべて同期改訂（重複ヘッダーピル・不要な枠線・重複ラベル・PR #26 の旧凡例帯の撤去、淡色凡例スウォッチの枠線補強、余白調整）。
- **検証条件**：`opus-5.5-high` / `gemini-4-neon-high` × 全 3 ケース（各 1 回、3 ケース合算）。

| バリアント | モデル | 合計時間 | 費用 | ツール数 | 出力枚数（計 3 件） | 評価側事後エラー | 主な所見 |
|---|---|---:|---:|---:|---:|---:|---|
| （参考）PR #29 相当 `2-Slim` | Opus 5.5 high | 907 秒 | $4.44 | 85 回 | 3 枚（各 1 枚） | 0 | 省言語化・0 スクリプト移行時点 |
| （参考）PR #29 相当 `2-Slim` | Gemini 4 Neon high | 1,870 秒 | — | 125 回 | 3 枚（各 1 枚） | 0 | 省言語化・0 スクリプト移行時点 |
| **PR #30（手本サンプル改善後）** | **Opus 5.5 high** | **702 秒** | **$3.93** | **70 回** | **3 枚（各 1 枚）** | **0（警告 0）** | 2-Slim 比 時間 −23%・費用 −11%・ツール −18%。`refactor-dependency-inversion` の重複サマリーピルが消失、淡色スウォッチ枠も安定 |
| **PR #30（手本サンプル改善後）** | **Gemini 4 Neon high** | **1,923 秒** | — | **127 回** | **3 枚（各 1 枚）** | **0（警告 0）** | 全件エラー・警告 0、淡色スウォッチ枠も安定。`refactor-dependency-inversion` では上部の要約ピルが残存（未編集の類似サンプル由来とみられる） |

**代表的な変化（`refactor-dependency-inversion` / Opus 5.5 high）** — 全ケース・両モデルの比較は [ケース別比較ページ](history/refactor-dependency-inversion.md) を参照。

<table>
<thead>
<tr>
  <th>Before：PR #29 時点（237 秒 / $1.05）</th>
  <th>After：PR #30 手本改善後（201 秒 / $1.01）</th>
</tr>
</thead>
<tbody>
<tr>
  <td><a href="history/2026-12-06-pr29-slim-no-script/refactor-dependency-inversion/opus-5.5-high/shipping-ports-refactor.drawio.svg"><img src="history/2026-12-06-pr29-slim-no-script/refactor-dependency-inversion/opus-5.5-high/shipping-ports-refactor.drawio.svg" width="420"></a></td>
  <td><a href="history/2026-12-06-pr30-polish-samples/refactor-dependency-inversion/opus-5.5-high/shipping-ports.drawio.svg"><img src="history/2026-12-06-pr30-polish-samples/refactor-dependency-inversion/opus-5.5-high/shipping-ports.drawio.svg" width="420"></a></td>
</tr>
</tbody>
</table>

---

## 2026-12-06 — スクリプト撤廃・省言語化（PR #29）

- **commit**：`b8987f3`
- **変更内容**：
  - PR #28 で追加した `scripts/drawio_tool.py`（1,363 行、うち約 730 行がヒューリスティック検査 `check`）と単体テストを削除し、0 スクリプト構成へ移行。
  - 主要 3 ファイル（`SKILL.md` / `references/drawio-style.md` / `references/drawio-workflow.md`）を **306 行 → 120 行（約 −61%）** へ省言語化し、2 倍 PNG の目視確認と手本サンプルへ委ねる構成へ整理。
- **検証条件**：`opus-5.5-high` / `gemini-4-neon-high` × 全 3 ケース（各 1 回、3 ケース合算）。

| バリアント | モデル | 合計時間 | 費用 | ツール数 | 出力枚数（計 3 件） | 評価側事後エラー | 主な所見 |
|---|---|---:|---:|---:|---:|---:|---|
| Baseline（PR #28 `db93f3e`・`drawio_tool.py` あり） | Opus 5.5 high | 1,153 秒 | $4.92 | 88 回 | 3 枚（各 1 枚） | 0 | 安定しているが `check` 往復で費用・ツール数が最大 |
| Baseline（PR #28 `db93f3e`・`drawio_tool.py` あり） | Gemini 4 Neon high | 1,743 秒 | — | 123 回 | 3 枚（各 1 枚） | 0 | 3 ケースとも安定 |
| 1-B（`check` 削除・画像/XML 補助のみ 530 行） | Opus 5.5 high | 1,019 秒 | $3.97 | 69 回 | 3 枚（各 1 枚） | 0 | `design-token-change` で行単位の簡潔な構成を生成 |
| 1-B（`check` 削除・画像/XML 補助のみ 530 行） | Gemini 4 Neon high | 1,922 秒 | — | 131 回 | 3 枚（各 1 枚） | 0 | `check` なしで 0 エラー・高品質を維持 |
| 1-A（0 スクリプト・現行規約 306 行） | Opus 5.5 high | 1,236 秒 | $5.19 | 82 回 | 3 枚（各 1 枚） | 0 | 0 スクリプトでも全件 0 エラー |
| 1-A（0 スクリプト・現行規約 306 行） | Gemini 4 Neon high | 2,178 秒 | — | 133 回 | 3 枚（各 1 枚） | 0 | 画像処理で自前 Python を書く分やや時間増 |
| **2-Slim（0 スクリプト・省言語化 116 行）** | **Opus 5.5 high** | **907 秒** | **$4.44** | **85 回** | **3 枚（各 1 枚）** | **0** | 1-A 比 時間 −27%・費用 −14%。画質維持・0 エラー |
| **2-Slim（0 スクリプト・省言語化 116 行）** | **Gemini 4 Neon high** | **1,870 秒** | — | **125 回** | **3 枚（各 1 枚）** | **0** | 1-A 比 時間 −14%、1-B より高速・0 エラー |
| （参考）2-Refined（0 スクリプト・細則追記＋レシピ 308 行） | Opus 5.5 high | 856 秒 | $4.11 | 74 回 | 3 枚（各 1 枚） | 1 | 重複ピルは消えたが既存コントラスト規約の逸脱 1 件 |
| （参考）2-Refined（0 スクリプト・細則追記＋レシピ 308 行） | Gemini 4 Neon high | 1,890 秒 | — | 118 回 | 3 枚（各 1 枚） | 1 | 重複ピルは消えたが既存コントラスト規約の逸脱 1 件 |

- **判断**：`check` スクリプトを外しても 2 倍 PNG 目視のみで全 18 実行（1-A / 1-B / 2-Slim）エラー 0 であり、省言語化（2-Slim）により 0 スクリプトのまま両モデルで高速化した。

**代表的な変化（`design-token-change` / Opus 5.5 high）** — 全ケースの比較は [ケース別比較ページ](history/design-token-change.md) を参照。

<table>
<thead>
<tr>
  <th>Before：PR #28 CLI あり（540 秒 / $1.82）</th>
  <th>After：PR #29 0スクリプト・省言語化（340 秒 / $1.75）</th>
</tr>
</thead>
<tbody>
<tr>
  <td><a href="history/2026-12-06-pr28-baseline/design-token-change/opus-5.5-high/status-colors.drawio.svg"><img src="history/2026-12-06-pr28-baseline/design-token-change/opus-5.5-high/status-colors.drawio.svg" width="420"></a></td>
  <td><a href="history/2026-12-06-pr29-slim-no-script/design-token-change/opus-5.5-high/status-colors.drawio.svg"><img src="history/2026-12-06-pr29-slim-no-script/design-token-change/opus-5.5-high/status-colors.drawio.svg" width="420"></a></td>
</tr>
</tbody>
</table>

---

## 2026-12-05 — 9 モデル構成への評価更新（PR #25）

- **commit**：`4b95f2d`（merge `77c90ea`） / **スキル指紋**：`a02608a7b585`（PR #20 の構造優先指針反映後、PR #26・PR #28 より前の時点）
- **対象モデル**：Claude 4 種（Opus 5.5 / Sonnet 5.5 / Haiku 5.5 / Fable 5.2）、Codex 2 種（GPT-6.2 Astra / Sol）、Gemini 3 種（Gemini 4 Neon / Hydrogen / Carbon）
- **所見**：全 9 モデル出力は [README.md](README.md) に公開中。この時点では Gemini 4 Neon（`aws-infra-change` 2 枚、`design-token-change` 3 枚）や Hydrogen で複数枚出力するケースがあったが、PR #28 の「原則 1 枚」指針反映後は全ケース 1 枚へ収束した（比較：[aws-infra-change](history/aws-infra-change.md#gemini-4-neon) / [design-token-change](history/design-token-change.md#gemini-4-neon)）。

---

## 2026-09-26 — 初期 7 モデル評価（commit `78feb7c`）

- **commit**：`78feb7c`（PR #20 の構造優先指針より前の時点）
- **対象モデル**：Claude 4 種（Opus 5.5 / Sonnet 5 / Haiku 4.5 / Fable 5.1）、Codex 3 種（GPT-6 Astra / Luna / Sol）
- **記録**：`opus-5.5`（effort `high`、3 ケース合算 846 秒 / $4.07 / 60 回）の出力を各ケースの歴代比較ページに保存している。
