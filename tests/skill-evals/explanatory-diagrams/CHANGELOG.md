# explanatory-diagrams ベンチマーク変更履歴（CHANGELOG）

スキル本体やサンプルの改訂ごとに、同じ 3 ケース（`aws-infra-change` / `design-token-change` / `refactor-dependency-inversion`）での出力品質・所要時間・費用・ツール呼び出し回数の推移を記録する。

最新の公開出力一覧は [README.md](README.md) を参照。

---

## 2026-12-06 — スクリプト撤廃・省言語化（`skill/slim-no-script`）

- **変更内容**：
  - PR #28 で追加した `scripts/drawio_tool.py`（1,363 行、うち約 730 行がヒューリスティック検査 `check`）と単体テストを削除し、0 スクリプト構成へ移行。
  - 主要 3 ファイル（`SKILL.md` / `references/drawio-style.md` / `references/drawio-workflow.md`）を **306 行 → 120 行（約 −61%）** へ省言語化し、2 倍 PNG の目視確認と手本サンプルへ委ねる構成へ整理。
- **検証条件**：`opus-5.5-high`（Claude Opus 5.5, effort `high`）および `gemini-4-neon-high`（Gemini 4 Neon, effort `high`）× 全 3 ケース（各 1 回、3 ケース合算）。

### 比較ベンチマーク（3 ケース合算）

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

- **判断**：`check` スクリプトを外しても 2 倍 PNG 目視のみで全 18 実行（1-A / 1-B / 2-Slim）エラー 0 であり、省言語化（2-Slim）により 0 スクリプトのまま両モデルで高速化した。重複ピル等の見た目は規約の肥大化ではなく、次 PR のサンプル手本改善で解消する。

---

## 2026-12-05 — 9 モデル構成への評価更新（PR #25 / commit `353b577`）

- **スキル指紋**：`a02608a7b585`（PR #26・PR #28 より前の時点）
- **対象モデル**：Claude 4 種（Opus 5.5 / Sonnet 5.5 / Haiku 5.5 / Fable 5.2）、Codex 2 種（GPT-6.2 Astra / Sol）、Gemini 3 種（Gemini 4 Neon / Hydrogen / Carbon）
- **記録**：現行の [outputs/](outputs/) および [README.md](README.md) に公開中。なお、この時点では Gemini 4 Neon / Hydrogen は複数枚出力するケースがあった（PR #28 の「原則 1 枚」指針反映後は全ケース 1 枚へ収束）。
