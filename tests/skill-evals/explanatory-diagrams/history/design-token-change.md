[← CHANGELOG.md](../CHANGELOG.md) | [aws-infra-change](aws-infra-change.md) | **design-token-change** | [refactor-dependency-inversion](refactor-dependency-inversion.md)

# 歴代出力の比較：design-token-change

同じ依頼文・同じ入力資料で、スキル改訂ごとに出力図がどう変化したかを**新しい順・フル幅**で並べている。

- 依頼文（[prompt.md](../cases/design-token-change/prompt.md)）：
  > input/ にあるデザイン変更のメモと画面の画像をもとに、この変更を PR 本文で説明する図を作って。図は out/ に置いて。
- ジャンプ：[Opus 5.5](#opus-55) / [Gemini 4 Neon](#gemini-4-neon)

---

## Opus 5.5

### 2026-12-06（9 モデル再評価・`26d94d6`）— 0 スクリプト・省言語化・手本改善後

`effort: xhigh`｜538 秒｜$2.40｜ツール 42 回｜評価側事後エラー 0（警告 0）｜淡色スウォッチ枠・3 列トークン表

![design-token-change Opus 5.5 9-model eval](2026-12-06-eval-9models/design-token-change/opus-5.5/status-colors.drawio.svg)

---

### PR #30（2026-12-06）— 手本サンプル改善

`effort: high`｜231 秒｜$1.35｜ツール 31 回｜評価側事後エラー 0（警告 0）｜淡色スウォッチの枠線が安定

![design-token-change Opus 5.5 PR #30](2026-12-06-pr30-polish-samples/design-token-change/opus-5.5-high/status-colors.drawio.svg)

---

### PR #29（2026-12-06）— 0 スクリプト・省言語化（`2-Slim`）

`effort: high`｜340 秒｜$1.75｜ツール 38 回｜評価側事後エラー 0

![design-token-change Opus 5.5 PR #29](2026-12-06-pr29-slim-no-script/design-token-change/opus-5.5-high/status-colors.drawio.svg)

---

### PR #28（2026-12-06）— チェック用 CLI `drawio_tool.py` あり（Baseline）

`effort: high`｜540 秒｜$1.82｜ツール 36 回｜評価側事後エラー 0

![design-token-change Opus 5.5 PR #28](2026-12-06-pr28-baseline/design-token-change/opus-5.5-high/status-colors.drawio.svg)

---

### PR #25（2026-12-05）— 構造優先指針反映後（9 モデル評価）

`effort: xhigh`｜485 秒｜$2.60｜ツール 50 回

![design-token-change Opus 5.5 PR #25](2026-12-05-pr25/design-token-change/opus-5.5/status-colors.drawio.svg)

---

### 2026-09-26（`78feb7c`）— 初期 7 モデル評価（構造優先指針より前）

`effort: high`｜230 秒｜$1.17｜ツール 22 回

![design-token-change Opus 5.5 78feb7c](2026-09-26-78feb7c/design-token-change/opus-5.5/status-colors.drawio.svg)

---

## Gemini 4 Neon

### 2026-12-06（9 モデル再評価・`26d94d6`）— 0 スクリプト・省言語化・手本改善後

`effort: xhigh`｜1,016 秒｜ツール 68 回｜1 枚出力（PR #25 の 3 枚から 1 枚へ統合）｜評価側事後エラー 0（警告 0）

![design-token-change Gemini 4 Neon 9-model eval](2026-12-06-eval-9models/design-token-change/gemini-4-neon/status-colors-before-after.drawio.svg)

---

### PR #30（2026-12-06）— 手本サンプル改善

`effort: high`｜963 秒｜ツール 61 回｜1 枚出力｜評価側事後エラー 0（警告 0）｜淡色スウォッチの枠線が安定

![design-token-change Gemini 4 Neon PR #30](2026-12-06-pr30-polish-samples/design-token-change/gemini-4-neon-high/status-colors-before-after.drawio.svg)

---

### PR #29（2026-12-06）— 0 スクリプト・省言語化（`2-Slim`）

`effort: high`｜713 秒｜ツール 55 回｜1 枚出力｜評価側事後エラー 0

![design-token-change Gemini 4 Neon PR #29](2026-12-06-pr29-slim-no-script/design-token-change/gemini-4-neon-high/status-colors-before-after.drawio.svg)

---

### PR #28（2026-12-06）— チェック用 CLI `drawio_tool.py` あり（Baseline）

`effort: high`｜606 秒｜ツール 46 回｜1 枚出力（PR #28 の「原則 1 枚」指針で 3 枚 → 1 枚へ収束）｜評価側事後エラー 0

![design-token-change Gemini 4 Neon PR #28](2026-12-06-pr28-baseline/design-token-change/gemini-4-neon-high/status-colors-before-after.drawio.svg)

---

### PR #25（2026-12-05）— 構造優先指針反映後（9 モデル評価）

`effort: xhigh`｜873 秒｜ツール 57 回｜**3 枚出力**（トークン一覧・注文一覧・お届け先編集を分割）

**1 枚目：`status-colors.drawio.svg`**
![design-token-change Gemini 4 Neon PR #25 (1)](2026-12-05-pr25/design-token-change/gemini-4-neon/status-colors.drawio.svg)

**2 枚目：`orders-before-after.drawio.svg`**
![design-token-change Gemini 4 Neon PR #25 (2)](2026-12-05-pr25/design-token-change/gemini-4-neon/orders-before-after.drawio.svg)

**3 枚目：`delivery-form-before-after.drawio.svg`**
![design-token-change Gemini 4 Neon PR #25 (3)](2026-12-05-pr25/design-token-change/gemini-4-neon/delivery-form-before-after.drawio.svg)
