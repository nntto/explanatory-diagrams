# explanatory-diagrams ベンチマーク変更履歴（CHANGELOG）

スキル本体やサンプルの改訂ごとに、同じ 3 ケースでの出力品質・所要時間・費用・ツール呼び出し回数の推移を記録する。

- [10 モデルの出力を比較する](README.md)

## 同じプロンプトでの歴代出力を見比べる

1 プロンプトごとに、歴代マイルストーンの出力図をフル幅で縦に並べて比較できるページを分けている（`publish` で上書きされる `outputs/` とは別に [`history/`](history/) へ保存）。

| ケース（同じ依頼文） | 題材 | 歴代比較ページ |
|---|---|---|
| `aws-infra-change` | 商品画像の保存・配信を EFS から S3＋CloudFront へ移行する AWS 構成図 | [歴代出力を比較する](history/aws-infra-change.md) |
| `design-token-change` | 管理画面の状態色（成功・警告・エラー）変更の画面比較＋トークン表 | [歴代出力を比較する](history/design-token-change.md) |
| `refactor-dependency-inversion` | 出荷処理から外部 SDK 3 種の直接依存を外すリファクタリング前後比較 | [歴代出力を比較する](history/refactor-dependency-inversion.md) |

---

## 2026-12-12 — GPT-6.3-Astra を追加

12 月 6 日の 9 モデルと同じスキル（`26d94d6`、SHA-256 `d2a646bee987`）、依頼文、入力資料で、`gpt-6.3-astra`（`xhigh`）を各ケース 1 回ずつ並列で実行した。既存の 9 モデルの結果はそのまま残した。

下表の時間は各ケースの所要時間。GPT-6.2-Astra は Codex CLI `0.170.0`、GPT-6.3-Astra は `0.177.1` で実行したため、時間差には実行環境の違いも含まれうる。

| ケース | GPT-6.2-Astra | GPT-6.3-Astra | GPT-6.3-Astra の出力 |
|---|---:|---:|---|
| 商品画像の保存と配信 | 492.1 秒 | 417.5 秒 | [図を開く](outputs/aws-infra-change/gpt-6.3-astra/run-1/product-images.drawio.svg) |
| 管理画面の状態色 | 332.1 秒 | 555.4 秒 | [図を開く](outputs/design-token-change/gpt-6.3-astra/run-1/status-colors.drawio.svg) |
| 出荷処理の依存関係 | 307.4 秒 | 352.6 秒 | [図を開く](outputs/refactor-dependency-inversion/gpt-6.3-astra/run-1/shipping-ports.drawio.svg) |

---

## 2026-12-06 — 9 モデル全件再評価（PR #29・#30 反映後）

- **commit**：`26d94d6` / **スキル指紋**：`d2a646bee987`（0 スクリプト・120 行省言語化・手本サンプル改善後の `main`）
- **CLI**：Claude Code `2.1.317` / `codex-cli 0.170.0` / `agy 1.5.25`
- **検証条件**：[suite.json](suite.json) 定義の全 9 モデル（`xhigh`、`gemini-4-carbon` のみ `high`）× 全 3 ケース ＝ 計 27 実行。出力一式を [outputs/](outputs/) および [README.md](README.md) へ公開更新。

### PR #25（旧スキル・306 行＋旧サンプル）との 9 モデル比較（3 ケース合算）

| モデル | effort | 時間（PR #25 → 今回） | 費用（PR #25 → 今回） | ツール数（PR #25 → 今回） | 出力枚数（計 3 件） | 評価側事後エラー / 警告 |
|---|---|---:|---:|---:|---:|---:|
| `opus-5.5` | xhigh | 1,717 → 1,898 秒 | $8.28 → **$7.72** (−7%) | 117 → **104 回** | 3 → 3 枚 | **0 / 0** |
| `sonnet-5.5` | xhigh | 1,511 → **1,310 秒** (−13%) | $4.18 → **$3.42** (−18%) | 110 → **93 回** | 4 → **3 枚** | **0 / 0** |
| `haiku-5.5` | xhigh | 1,024 → 1,070 秒 | $0.80 → **$0.70** (−13%) | 112 → **101 回** | 3 → 4 枚 | **0 / 0** |
| `fable-5.2` | xhigh | 2,816 → **2,452 秒** (−13%) | $21.19 → **$17.96** (−15%) | 161 → **125 回** | 3 → 3 枚 | **0 / 0** |
| `gpt-6.2-astra` | xhigh | 888 → 1,131 秒 | — | 101 → 120 回 | 3 → 3 枚 | **0 / 0** |
| `gpt-6.2-sol` | xhigh | 956 → 1,081 秒 | — | 125 → 150 回 | 3 → 3 枚 | **0 / 0** |
| `gemini-4-neon` | xhigh | 2,722 → 2,721 秒 | — | 161 → **152 回** | 6 → **3 枚** | **0 / 0** |
| `gemini-4-hydrogen` | xhigh | 1,938 → 2,095 秒 | — | 210 → **183 回** | 7 → **3 枚** | **0 / 0** |
| `gemini-4-carbon` | high | 4,560 → **3,717 秒** (−18%) | — | 171 → **163 回** | 3 → 3 枚 | **0 / 0** |

- **総評**：チェック用スクリプトなし・省言語化 120 行の構成で、**全 9 モデル・計 28 枚の生成図すべて評価側事後エラー 0・警告 0** を達成。Claude 全 4 モデルで費用 −7%〜−18%・ツール数 −10%〜−22% を削減し、PR #25 で複数枚に分裂していた `sonnet-5.5`・`gemini-4-neon`・`gemini-4-hydrogen` も全ケース 1 枚へ収束した（`haiku-5.5` のみ `design-token-change` で同図の `.drawio.svg` と `.drawio.png` を併記出力）。

**代表的な変化（`design-token-change` / Opus 5.5 xhigh）** — 3 ケースすべての歴代比較は上部のケース別比較ページを参照。

<table>
<thead>
<tr>
  <th>Before：PR #25 時点（485 秒 / $2.60）</th>
  <th>After：今回 9 モデル再評価（538 秒 / $2.40）</th>
</tr>
</thead>
<tbody>
<tr>
  <td><a href="history/2026-12-05-pr25/design-token-change/opus-5.5/status-colors.drawio.svg"><img src="history/2026-12-05-pr25/design-token-change/opus-5.5/status-colors.drawio.svg" width="420"></a></td>
  <td><a href="history/2026-12-06-eval-9models/design-token-change/opus-5.5/status-colors.drawio.svg"><img src="history/2026-12-06-eval-9models/design-token-change/opus-5.5/status-colors.drawio.svg" width="420"></a></td>
</tr>
</tbody>
</table>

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
