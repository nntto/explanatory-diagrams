[← CHANGELOG.md](../CHANGELOG.md) | [aws-infra-change](aws-infra-change.md) | [design-token-change](design-token-change.md) | **refactor-dependency-inversion**

# 歴代出力の比較：refactor-dependency-inversion

同じ依頼文・同じ入力資料で、スキル改訂ごとに出力図がどう変化したかを**新しい順・フル幅**で並べている。

- 依頼文（[prompt.md](../cases/refactor-dependency-inversion/prompt.md)）：
  > repo/ の今のブランチのリファクタリングを、PR 本文で説明する図にして。main との差分と notes.md を見て。図はこのディレクトリの out/ に置いて。
- ジャンプ：[Opus 5.5](#opus-55) / [Gemini 4 Neon](#gemini-4-neon)

---

## Opus 5.5

### 2026-12-06（9 モデル再評価・`26d94d6`）— 0 スクリプト・省言語化・手本改善後

`effort: xhigh`｜496 秒｜$2.32｜ツール 33 回｜評価側事後エラー 0（警告 0）

![refactor-dependency-inversion Opus 5.5 9-model eval](2026-12-06-eval-9models/refactor-dependency-inversion/opus-5.5/shipping-ports.drawio.svg)

---

### PR #30（2026-12-06）— 手本サンプル改善

`effort: high`｜201 秒｜$1.01｜ツール 15 回｜評価側事後エラー 0（警告 0）｜上部の重複サマリーピルが消失

![refactor-dependency-inversion Opus 5.5 PR #30](2026-12-06-pr30-polish-samples/refactor-dependency-inversion/opus-5.5-high/shipping-ports.drawio.svg)

---

### PR #29（2026-12-06）— 0 スクリプト・省言語化（`2-Slim`）

`effort: high`｜237 秒｜$1.05｜ツール 18 回｜評価側事後エラー 0

![refactor-dependency-inversion Opus 5.5 PR #29](2026-12-06-pr29-slim-no-script/refactor-dependency-inversion/opus-5.5-high/shipping-ports-refactor.drawio.svg)

---

### PR #28（2026-12-06）— チェック用 CLI `drawio_tool.py` あり（Baseline）

`effort: high`｜280 秒｜$1.17｜ツール 20 回｜評価側事後エラー 0

![refactor-dependency-inversion Opus 5.5 PR #28](2026-12-06-pr28-baseline/refactor-dependency-inversion/opus-5.5-high/shipping-ports.drawio.svg)

---

### PR #25（2026-12-05）— 構造優先指針反映後（9 モデル評価）

`effort: xhigh`｜456 秒｜$2.14｜ツール 28 回

![refactor-dependency-inversion Opus 5.5 PR #25](2026-12-05-pr25/refactor-dependency-inversion/opus-5.5/shipping-ports.drawio.svg)

---

### 2026-09-26（`78feb7c`）— 初期 7 モデル評価（構造優先指針より前）

`effort: high`｜264 秒｜$1.32｜ツール 20 回

![refactor-dependency-inversion Opus 5.5 78feb7c](2026-09-26-78feb7c/refactor-dependency-inversion/opus-5.5/shipping-ports.drawio.svg)

---

## Gemini 4 Neon

### 2026-12-06（9 モデル再評価・`26d94d6`）— 0 スクリプト・省言語化・手本改善後

`effort: xhigh`｜704 秒｜ツール 37 回｜評価側事後エラー 0（警告 0）

![refactor-dependency-inversion Gemini 4 Neon 9-model eval](2026-12-06-eval-9models/refactor-dependency-inversion/gemini-4-neon/shipping-ports-refactor.drawio.svg)

---

### PR #30（2026-12-06）— 手本サンプル改善

`effort: high`｜440 秒｜ツール 26 回｜評価側事後エラー 0（警告 0）｜上部の要約ピルは残存

![refactor-dependency-inversion Gemini 4 Neon PR #30](2026-12-06-pr30-polish-samples/refactor-dependency-inversion/gemini-4-neon-high/shipping-ports-refactor.drawio.svg)

---

### PR #29（2026-12-06）— 0 スクリプト・省言語化（`2-Slim`）

`effort: high`｜550 秒｜ツール 34 回｜評価側事後エラー 0

![refactor-dependency-inversion Gemini 4 Neon PR #29](2026-12-06-pr29-slim-no-script/refactor-dependency-inversion/gemini-4-neon-high/shipping-ports-refactor.drawio.svg)

---

### PR #28（2026-12-06）— チェック用 CLI `drawio_tool.py` あり（Baseline）

`effort: high`｜526 秒｜ツール 34 回｜評価側事後エラー 0

![refactor-dependency-inversion Gemini 4 Neon PR #28](2026-12-06-pr28-baseline/refactor-dependency-inversion/gemini-4-neon-high/shipping-ports-refactor.drawio.svg)

---

### PR #25（2026-12-05）— 構造優先指針反映後（9 モデル評価）

`effort: xhigh`｜848 秒｜ツール 47 回

![refactor-dependency-inversion Gemini 4 Neon PR #25](2026-12-05-pr25/refactor-dependency-inversion/gemini-4-neon/shipping-ports-before-after.drawio.svg)
