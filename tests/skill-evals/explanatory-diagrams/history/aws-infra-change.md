[← CHANGELOG.md](../CHANGELOG.md) | **aws-infra-change** | [design-token-change](design-token-change.md) | [refactor-dependency-inversion](refactor-dependency-inversion.md)

# 歴代出力の比較：aws-infra-change

同じ依頼文・同じ入力資料で、スキル改訂ごとに出力図がどう変化したかを**新しい順・フル幅**で並べている。

- 依頼文（[prompt.md](../cases/aws-infra-change/prompt.md)）：
  > input/ にあるインフラの変更のメモと Terraform の差分をもとに、この変更を PR 本文で説明する図を作って。図は out/ に置いて。
- ジャンプ：[Opus 5.5](#opus-55) / [Gemini 4 Neon](#gemini-4-neon)

---

## Opus 5.5

### 2026-12-06（9 モデル再評価・`26d94d6`）— 0 スクリプト・省言語化・手本改善後

`effort: xhigh`｜864 秒｜$3.00｜ツール 29 回｜評価側事後エラー 0（警告 0）

![aws-infra-change Opus 5.5 9-model eval](2026-12-06-eval-9models/aws-infra-change/opus-5.5/product-images-s3-cloudfront.drawio.svg)

---

### PR #30（2026-12-06）— 手本サンプル改善

`effort: high`｜270 秒｜$1.57｜ツール 24 回｜評価側事後エラー 0（警告 0）

![aws-infra-change Opus 5.5 PR #30](2026-12-06-pr30-polish-samples/aws-infra-change/opus-5.5-high/product-images-s3-cloudfront.drawio.svg)

---

### PR #29（2026-12-06）— 0 スクリプト・省言語化（`2-Slim`）

`effort: high`｜331 秒｜$1.64｜ツール 29 回｜評価側事後エラー 0

![aws-infra-change Opus 5.5 PR #29](2026-12-06-pr29-slim-no-script/aws-infra-change/opus-5.5-high/product-images.drawio.svg)

---

### PR #28（2026-12-06）— チェック用 CLI `drawio_tool.py` あり（Baseline）

`effort: high`｜332 秒｜$1.93｜ツール 32 回｜評価側事後エラー 0

![aws-infra-change Opus 5.5 PR #28](2026-12-06-pr28-baseline/aws-infra-change/opus-5.5-high/product-images-s3-cloudfront.drawio.svg)

---

### PR #25（2026-12-05）— 構造優先指針反映後（9 モデル評価）

`effort: xhigh`｜776 秒｜$3.54｜ツール 39 回

![aws-infra-change Opus 5.5 PR #25](2026-12-05-pr25/aws-infra-change/opus-5.5/product-images-s3-cloudfront.drawio.svg)

---

### 2026-09-26（`78feb7c`）— 初期 7 モデル評価（構造優先指針より前）

`effort: high`｜352 秒｜$1.58｜ツール 18 回

![aws-infra-change Opus 5.5 78feb7c](2026-09-26-78feb7c/aws-infra-change/opus-5.5/product-images-s3.drawio.svg)

---

## Gemini 4 Neon

### 2026-12-06（9 モデル再評価・`26d94d6`）— 0 スクリプト・省言語化・手本改善後

`effort: xhigh`｜1,001 秒｜ツール 47 回｜1 枚出力（PR #25 の 2 枚から 1 枚へ統合）｜評価側事後エラー 0（警告 0）

![aws-infra-change Gemini 4 Neon 9-model eval](2026-12-06-eval-9models/aws-infra-change/gemini-4-neon/product-images-s3-cloudfront.drawio.svg)

---

### PR #30（2026-12-06）— 手本サンプル改善

`effort: high`｜520 秒｜ツール 40 回｜1 枚出力｜評価側事後エラー 0（警告 0）

![aws-infra-change Gemini 4 Neon PR #30](2026-12-06-pr30-polish-samples/aws-infra-change/gemini-4-neon-high/product-images-s3-cloudfront.drawio.svg)

---

### PR #29（2026-12-06）— 0 スクリプト・省言語化（`2-Slim`）

`effort: high`｜607 秒｜ツール 36 回｜1 枚出力｜評価側事後エラー 0

![aws-infra-change Gemini 4 Neon PR #29](2026-12-06-pr29-slim-no-script/aws-infra-change/gemini-4-neon-high/product-images-s3-cloudfront.drawio.svg)

---

### PR #28（2026-12-06）— チェック用 CLI `drawio_tool.py` あり（Baseline）

`effort: high`｜610 秒｜ツール 43 回｜1 枚出力（PR #28 の「原則 1 枚」指針で 1 枚へ収束）｜評価側事後エラー 0

![aws-infra-change Gemini 4 Neon PR #28](2026-12-06-pr28-baseline/aws-infra-change/gemini-4-neon-high/product-images-s3-cloudfront.drawio.svg)

---

### PR #25（2026-12-05）— 構造優先指針反映後（9 モデル評価）

`effort: xhigh`｜1,001 秒｜ツール 57 回｜**2 枚出力**（構成差分とデータフローを分割）

**1 枚目：`aws-architecture-diff.drawio.svg`**
![aws-infra-change Gemini 4 Neon PR #25 (1)](2026-12-05-pr25/aws-infra-change/gemini-4-neon/aws-architecture-diff.drawio.svg)

**2 枚目：`image-flow-before-after.drawio.svg`**
![aws-infra-change Gemini 4 Neon PR #25 (2)](2026-12-05-pr25/aws-infra-change/gemini-4-neon/image-flow-before-after.drawio.svg)
