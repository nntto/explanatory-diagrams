# explanatory-diagrams ベンチマーク変更履歴（CHANGELOG）

スキル本体やサンプルの改訂ごとに、同じ 3 ケース（`aws-infra-change` / `design-token-change` / `refactor-dependency-inversion`）での出力図の変化と、所要時間・費用・ツール呼び出し回数の推移を記録する。

- 最新の 9 モデル公開出力一覧：[README.md](README.md)
- 歴代マイルストーンの保存スナップショット：[history/](history/)（将来の `publish` で `outputs/` が上書きされても参照できるよう独立保存）

## 目次

- [同じプロンプトでの歴代出力の比較](#同じプロンプトでの歴代出力の比較)
  - [1. aws-infra-change](#1-aws-infra-change)
  - [2. design-token-change](#2-design-token-change)
  - [3. refactor-dependency-inversion](#3-refactor-dependency-inversion)
- [改訂ごとのベンチマーク詳細](#改訂ごとのベンチマーク詳細)
  - [2026-12-06 — 手本サンプル・リファレンス図の改善（PR #30）](#2026-12-06--手本サンプルリファレンス図の改善pr-30)
  - [2026-12-06 — スクリプト撤廃・省言語化（PR #29）](#2026-12-06--スクリプト撤廃省言語化pr-29)
  - [2026-12-05 — 9 モデル構成への評価更新（PR #25）](#2026-12-05--9-モデル構成への評価更新pr-25)
  - [2026-09-26 — 初期 7 モデル評価（commit 78feb7c）](#2026-09-26--初期-7-モデル評価commit-78feb7c)

---

## 同じプロンプトでの歴代出力の比較

各サムネイルをクリックすると原寸の `.drawio.svg` を開ける。ページ内で等倍比較したい場合は、各ケース直下の「フルサイズで順に見比べる」を開く。

※ `PR #25` は `effort: xhigh`、それ以外のマイルストーン（`78feb7c`・`PR #28`・`PR #29`・`PR #30`）は `effort: high` で実行した。

### 1. aws-infra-change

依頼文（[prompt.md](cases/aws-infra-change/prompt.md)）：

> input/ にあるインフラの変更のメモと Terraform の差分をもとに、この変更を PR 本文で説明する図を作って。図は out/ に置いて。

#### Opus 5.5

<table>
<thead>
<tr>
  <th>2026-09-26<br><code>78feb7c</code> (high)</th>
  <th>2026-12-05<br>PR #25 (xhigh)</th>
  <th>2026-12-06<br>PR #28 CLIあり (high)</th>
  <th>2026-12-06<br>PR #29 0スクリプト・省言語化 (high)</th>
  <th>2026-12-06<br>PR #30 手本改善 (high)</th>
</tr>
</thead>
<tbody>
<tr>
  <td><a href="history/2026-09-26-78feb7c/aws-infra-change/opus-5.5/product-images-s3.drawio.svg"><img src="history/2026-09-26-78feb7c/aws-infra-change/opus-5.5/product-images-s3.drawio.svg" width="200"></a></td>
  <td><a href="history/2026-12-05-pr25/aws-infra-change/opus-5.5/product-images-s3-cloudfront.drawio.svg"><img src="history/2026-12-05-pr25/aws-infra-change/opus-5.5/product-images-s3-cloudfront.drawio.svg" width="200"></a></td>
  <td><a href="history/2026-12-06-pr28-baseline/aws-infra-change/opus-5.5-high/product-images-s3-cloudfront.drawio.svg"><img src="history/2026-12-06-pr28-baseline/aws-infra-change/opus-5.5-high/product-images-s3-cloudfront.drawio.svg" width="200"></a></td>
  <td><a href="history/2026-12-06-pr29-slim-no-script/aws-infra-change/opus-5.5-high/product-images.drawio.svg"><img src="history/2026-12-06-pr29-slim-no-script/aws-infra-change/opus-5.5-high/product-images.drawio.svg" width="200"></a></td>
  <td><a href="history/2026-12-06-pr30-polish-samples/aws-infra-change/opus-5.5-high/product-images-s3-cloudfront.drawio.svg"><img src="history/2026-12-06-pr30-polish-samples/aws-infra-change/opus-5.5-high/product-images-s3-cloudfront.drawio.svg" width="200"></a></td>
</tr>
<tr>
  <td>352 秒 / $1.58 / 18 回</td>
  <td>776 秒 / $3.54 / 39 回</td>
  <td>332 秒 / $1.93 / 32 回</td>
  <td>331 秒 / $1.64 / 29 回</td>
  <td><strong>270 秒 / $1.57 / 24 回</strong></td>
</tr>
</tbody>
</table>

#### Gemini 4 Neon

<table>
<thead>
<tr>
  <th>2026-12-05<br>PR #25 (xhigh)</th>
  <th>2026-12-06<br>PR #28 CLIあり (high)</th>
  <th>2026-12-06<br>PR #29 0スクリプト・省言語化 (high)</th>
  <th>2026-12-06<br>PR #30 手本改善 (high)</th>
</tr>
</thead>
<tbody>
<tr>
  <td>
    <a href="history/2026-12-05-pr25/aws-infra-change/gemini-4-neon/aws-architecture-diff.drawio.svg"><img src="history/2026-12-05-pr25/aws-infra-change/gemini-4-neon/aws-architecture-diff.drawio.svg" width="220"></a><br>
    <a href="history/2026-12-05-pr25/aws-infra-change/gemini-4-neon/image-flow-before-after.drawio.svg"><img src="history/2026-12-05-pr25/aws-infra-change/gemini-4-neon/image-flow-before-after.drawio.svg" width="220"></a>
  </td>
  <td><a href="history/2026-12-06-pr28-baseline/aws-infra-change/gemini-4-neon-high/product-images-s3-cloudfront.drawio.svg"><img src="history/2026-12-06-pr28-baseline/aws-infra-change/gemini-4-neon-high/product-images-s3-cloudfront.drawio.svg" width="220"></a></td>
  <td><a href="history/2026-12-06-pr29-slim-no-script/aws-infra-change/gemini-4-neon-high/product-images-s3-cloudfront.drawio.svg"><img src="history/2026-12-06-pr29-slim-no-script/aws-infra-change/gemini-4-neon-high/product-images-s3-cloudfront.drawio.svg" width="220"></a></td>
  <td><a href="history/2026-12-06-pr30-polish-samples/aws-infra-change/gemini-4-neon-high/product-images-s3-cloudfront.drawio.svg"><img src="history/2026-12-06-pr30-polish-samples/aws-infra-change/gemini-4-neon-high/product-images-s3-cloudfront.drawio.svg" width="220"></a></td>
</tr>
<tr>
  <td>1,001 秒 / 57 回（2 枚出力）</td>
  <td>610 秒 / 43 回（1 枚）</td>
  <td>607 秒 / 36 回（1 枚）</td>
  <td><strong>520 秒 / 40 回（1 枚）</strong></td>
</tr>
</tbody>
</table>

<details><summary>フルサイズで順に見比べる（aws-infra-change：Opus 5.5 / Gemini 4 Neon）</summary>

**Opus 5.5 — 2026-09-26 (`78feb7c`)**
![aws-infra-change Opus 5.5 78feb7c](history/2026-09-26-78feb7c/aws-infra-change/opus-5.5/product-images-s3.drawio.svg)

**Opus 5.5 — 2026-12-05 (PR #25)**
![aws-infra-change Opus 5.5 PR #25](history/2026-12-05-pr25/aws-infra-change/opus-5.5/product-images-s3-cloudfront.drawio.svg)

**Opus 5.5 — 2026-12-06 (PR #28 Baseline)**
![aws-infra-change Opus 5.5 PR #28](history/2026-12-06-pr28-baseline/aws-infra-change/opus-5.5-high/product-images-s3-cloudfront.drawio.svg)

**Opus 5.5 — 2026-12-06 (PR #29 0 スクリプト・省言語化)**
![aws-infra-change Opus 5.5 PR #29](history/2026-12-06-pr29-slim-no-script/aws-infra-change/opus-5.5-high/product-images.drawio.svg)

**Opus 5.5 — 2026-12-06 (PR #30 手本改善)**
![aws-infra-change Opus 5.5 PR #30](history/2026-12-06-pr30-polish-samples/aws-infra-change/opus-5.5-high/product-images-s3-cloudfront.drawio.svg)

**Gemini 4 Neon — 2026-12-05 (PR #25・1 枚目 / 2 枚目)**
![aws-infra-change Gemini 4 Neon PR #25 (1)](history/2026-12-05-pr25/aws-infra-change/gemini-4-neon/aws-architecture-diff.drawio.svg)
![aws-infra-change Gemini 4 Neon PR #25 (2)](history/2026-12-05-pr25/aws-infra-change/gemini-4-neon/image-flow-before-after.drawio.svg)

**Gemini 4 Neon — 2026-12-06 (PR #28 Baseline)**
![aws-infra-change Gemini 4 Neon PR #28](history/2026-12-06-pr28-baseline/aws-infra-change/gemini-4-neon-high/product-images-s3-cloudfront.drawio.svg)

**Gemini 4 Neon — 2026-12-06 (PR #29 0 スクリプト・省言語化)**
![aws-infra-change Gemini 4 Neon PR #29](history/2026-12-06-pr29-slim-no-script/aws-infra-change/gemini-4-neon-high/product-images-s3-cloudfront.drawio.svg)

**Gemini 4 Neon — 2026-12-06 (PR #30 手本改善)**
![aws-infra-change Gemini 4 Neon PR #30](history/2026-12-06-pr30-polish-samples/aws-infra-change/gemini-4-neon-high/product-images-s3-cloudfront.drawio.svg)

</details>

---

### 2. design-token-change

依頼文（[prompt.md](cases/design-token-change/prompt.md)）：

> input/ にあるデザイン変更のメモと画面の画像をもとに、この変更を PR 本文で説明する図を作って。図は out/ に置いて。

#### Opus 5.5

<table>
<thead>
<tr>
  <th>2026-09-26<br><code>78feb7c</code> (high)</th>
  <th>2026-12-05<br>PR #25 (xhigh)</th>
  <th>2026-12-06<br>PR #28 CLIあり (high)</th>
  <th>2026-12-06<br>PR #29 0スクリプト・省言語化 (high)</th>
  <th>2026-12-06<br>PR #30 手本改善 (high)</th>
</tr>
</thead>
<tbody>
<tr>
  <td><a href="history/2026-09-26-78feb7c/design-token-change/opus-5.5/status-colors.drawio.svg"><img src="history/2026-09-26-78feb7c/design-token-change/opus-5.5/status-colors.drawio.svg" width="200"></a></td>
  <td><a href="history/2026-12-05-pr25/design-token-change/opus-5.5/status-colors.drawio.svg"><img src="history/2026-12-05-pr25/design-token-change/opus-5.5/status-colors.drawio.svg" width="200"></a></td>
  <td><a href="history/2026-12-06-pr28-baseline/design-token-change/opus-5.5-high/status-colors.drawio.svg"><img src="history/2026-12-06-pr28-baseline/design-token-change/opus-5.5-high/status-colors.drawio.svg" width="200"></a></td>
  <td><a href="history/2026-12-06-pr29-slim-no-script/design-token-change/opus-5.5-high/status-colors.drawio.svg"><img src="history/2026-12-06-pr29-slim-no-script/design-token-change/opus-5.5-high/status-colors.drawio.svg" width="200"></a></td>
  <td><a href="history/2026-12-06-pr30-polish-samples/design-token-change/opus-5.5-high/status-colors.drawio.svg"><img src="history/2026-12-06-pr30-polish-samples/design-token-change/opus-5.5-high/status-colors.drawio.svg" width="200"></a></td>
</tr>
<tr>
  <td>230 秒 / $1.17 / 22 回</td>
  <td>485 秒 / $2.60 / 50 回</td>
  <td>540 秒 / $1.82 / 36 回</td>
  <td>340 秒 / $1.75 / 38 回</td>
  <td><strong>231 秒 / $1.35 / 31 回</strong></td>
</tr>
</tbody>
</table>

#### Gemini 4 Neon

<table>
<thead>
<tr>
  <th>2026-12-05<br>PR #25 (xhigh)</th>
  <th>2026-12-06<br>PR #28 CLIあり (high)</th>
  <th>2026-12-06<br>PR #29 0スクリプト・省言語化 (high)</th>
  <th>2026-12-06<br>PR #30 手本改善 (high)</th>
</tr>
</thead>
<tbody>
<tr>
  <td>
    <a href="history/2026-12-05-pr25/design-token-change/gemini-4-neon/status-colors.drawio.svg"><img src="history/2026-12-05-pr25/design-token-change/gemini-4-neon/status-colors.drawio.svg" width="220"></a><br>
    <a href="history/2026-12-05-pr25/design-token-change/gemini-4-neon/orders-before-after.drawio.svg"><img src="history/2026-12-05-pr25/design-token-change/gemini-4-neon/orders-before-after.drawio.svg" width="220"></a><br>
    <a href="history/2026-12-05-pr25/design-token-change/gemini-4-neon/delivery-form-before-after.drawio.svg"><img src="history/2026-12-05-pr25/design-token-change/gemini-4-neon/delivery-form-before-after.drawio.svg" width="220"></a>
  </td>
  <td><a href="history/2026-12-06-pr28-baseline/design-token-change/gemini-4-neon-high/status-colors-before-after.drawio.svg"><img src="history/2026-12-06-pr28-baseline/design-token-change/gemini-4-neon-high/status-colors-before-after.drawio.svg" width="220"></a></td>
  <td><a href="history/2026-12-06-pr29-slim-no-script/design-token-change/gemini-4-neon-high/status-colors-before-after.drawio.svg"><img src="history/2026-12-06-pr29-slim-no-script/design-token-change/gemini-4-neon-high/status-colors-before-after.drawio.svg" width="220"></a></td>
  <td><a href="history/2026-12-06-pr30-polish-samples/design-token-change/gemini-4-neon-high/status-colors-before-after.drawio.svg"><img src="history/2026-12-06-pr30-polish-samples/design-token-change/gemini-4-neon-high/status-colors-before-after.drawio.svg" width="220"></a></td>
</tr>
<tr>
  <td>873 秒 / 57 回（3 枚出力）</td>
  <td>606 秒 / 46 回（1 枚）</td>
  <td>713 秒 / 55 回（1 枚）</td>
  <td>963 秒 / 61 回（1 枚・淡色枠安定）</td>
</tr>
</tbody>
</table>

<details><summary>フルサイズで順に見比べる（design-token-change：Opus 5.5 / Gemini 4 Neon）</summary>

**Opus 5.5 — 2026-09-26 (`78feb7c`)**
![design-token-change Opus 5.5 78feb7c](history/2026-09-26-78feb7c/design-token-change/opus-5.5/status-colors.drawio.svg)

**Opus 5.5 — 2026-12-05 (PR #25)**
![design-token-change Opus 5.5 PR #25](history/2026-12-05-pr25/design-token-change/opus-5.5/status-colors.drawio.svg)

**Opus 5.5 — 2026-12-06 (PR #28 Baseline)**
![design-token-change Opus 5.5 PR #28](history/2026-12-06-pr28-baseline/design-token-change/opus-5.5-high/status-colors.drawio.svg)

**Opus 5.5 — 2026-12-06 (PR #29 0 スクリプト・省言語化)**
![design-token-change Opus 5.5 PR #29](history/2026-12-06-pr29-slim-no-script/design-token-change/opus-5.5-high/status-colors.drawio.svg)

**Opus 5.5 — 2026-12-06 (PR #30 手本改善)**
![design-token-change Opus 5.5 PR #30](history/2026-12-06-pr30-polish-samples/design-token-change/opus-5.5-high/status-colors.drawio.svg)

**Gemini 4 Neon — 2026-12-05 (PR #25・1〜3 枚目)**
![design-token-change Gemini 4 Neon PR #25 (1)](history/2026-12-05-pr25/design-token-change/gemini-4-neon/status-colors.drawio.svg)
![design-token-change Gemini 4 Neon PR #25 (2)](history/2026-12-05-pr25/design-token-change/gemini-4-neon/orders-before-after.drawio.svg)
![design-token-change Gemini 4 Neon PR #25 (3)](history/2026-12-05-pr25/design-token-change/gemini-4-neon/delivery-form-before-after.drawio.svg)

**Gemini 4 Neon — 2026-12-06 (PR #28 Baseline)**
![design-token-change Gemini 4 Neon PR #28](history/2026-12-06-pr28-baseline/design-token-change/gemini-4-neon-high/status-colors-before-after.drawio.svg)

**Gemini 4 Neon — 2026-12-06 (PR #29 0 スクリプト・省言語化)**
![design-token-change Gemini 4 Neon PR #29](history/2026-12-06-pr29-slim-no-script/design-token-change/gemini-4-neon-high/status-colors-before-after.drawio.svg)

**Gemini 4 Neon — 2026-12-06 (PR #30 手本改善)**
![design-token-change Gemini 4 Neon PR #30](history/2026-12-06-pr30-polish-samples/design-token-change/gemini-4-neon-high/status-colors-before-after.drawio.svg)

</details>

---

### 3. refactor-dependency-inversion

依頼文（[prompt.md](cases/refactor-dependency-inversion/prompt.md)）：

> repo/ の今のブランチのリファクタリングを、PR 本文で説明する図にして。main との差分と notes.md を見て。図はこのディレクトリの out/ に置いて。

#### Opus 5.5

<table>
<thead>
<tr>
  <th>2026-09-26<br><code>78feb7c</code> (high)</th>
  <th>2026-12-05<br>PR #25 (xhigh)</th>
  <th>2026-12-06<br>PR #28 CLIあり (high)</th>
  <th>2026-12-06<br>PR #29 0スクリプト・省言語化 (high)</th>
  <th>2026-12-06<br>PR #30 手本改善 (high)</th>
</tr>
</thead>
<tbody>
<tr>
  <td><a href="history/2026-09-26-78feb7c/refactor-dependency-inversion/opus-5.5/shipping-ports.drawio.svg"><img src="history/2026-09-26-78feb7c/refactor-dependency-inversion/opus-5.5/shipping-ports.drawio.svg" width="200"></a></td>
  <td><a href="history/2026-12-05-pr25/refactor-dependency-inversion/opus-5.5/shipping-ports.drawio.svg"><img src="history/2026-12-05-pr25/refactor-dependency-inversion/opus-5.5/shipping-ports.drawio.svg" width="200"></a></td>
  <td><a href="history/2026-12-06-pr28-baseline/refactor-dependency-inversion/opus-5.5-high/shipping-ports.drawio.svg"><img src="history/2026-12-06-pr28-baseline/refactor-dependency-inversion/opus-5.5-high/shipping-ports.drawio.svg" width="200"></a></td>
  <td><a href="history/2026-12-06-pr29-slim-no-script/refactor-dependency-inversion/opus-5.5-high/shipping-ports-refactor.drawio.svg"><img src="history/2026-12-06-pr29-slim-no-script/refactor-dependency-inversion/opus-5.5-high/shipping-ports-refactor.drawio.svg" width="200"></a></td>
  <td><a href="history/2026-12-06-pr30-polish-samples/refactor-dependency-inversion/opus-5.5-high/shipping-ports.drawio.svg"><img src="history/2026-12-06-pr30-polish-samples/refactor-dependency-inversion/opus-5.5-high/shipping-ports.drawio.svg" width="200"></a></td>
</tr>
<tr>
  <td>264 秒 / $1.32 / 20 回</td>
  <td>456 秒 / $2.14 / 28 回</td>
  <td>280 秒 / $1.17 / 20 回</td>
  <td>237 秒 / $1.05 / 18 回</td>
  <td><strong>201 秒 / $1.01 / 15 回</strong>（重複ピル消失）</td>
</tr>
</tbody>
</table>

#### Gemini 4 Neon

<table>
<thead>
<tr>
  <th>2026-12-05<br>PR #25 (xhigh)</th>
  <th>2026-12-06<br>PR #28 CLIあり (high)</th>
  <th>2026-12-06<br>PR #29 0スクリプト・省言語化 (high)</th>
  <th>2026-12-06<br>PR #30 手本改善 (high)</th>
</tr>
</thead>
<tbody>
<tr>
  <td><a href="history/2026-12-05-pr25/refactor-dependency-inversion/gemini-4-neon/shipping-ports-before-after.drawio.svg"><img src="history/2026-12-05-pr25/refactor-dependency-inversion/gemini-4-neon/shipping-ports-before-after.drawio.svg" width="220"></a></td>
  <td><a href="history/2026-12-06-pr28-baseline/refactor-dependency-inversion/gemini-4-neon-high/shipping-ports-refactor.drawio.svg"><img src="history/2026-12-06-pr28-baseline/refactor-dependency-inversion/gemini-4-neon-high/shipping-ports-refactor.drawio.svg" width="220"></a></td>
  <td><a href="history/2026-12-06-pr29-slim-no-script/refactor-dependency-inversion/gemini-4-neon-high/shipping-ports-refactor.drawio.svg"><img src="history/2026-12-06-pr29-slim-no-script/refactor-dependency-inversion/gemini-4-neon-high/shipping-ports-refactor.drawio.svg" width="220"></a></td>
  <td><a href="history/2026-12-06-pr30-polish-samples/refactor-dependency-inversion/gemini-4-neon-high/shipping-ports-refactor.drawio.svg"><img src="history/2026-12-06-pr30-polish-samples/refactor-dependency-inversion/gemini-4-neon-high/shipping-ports-refactor.drawio.svg" width="220"></a></td>
</tr>
<tr>
  <td>848 秒 / 47 回</td>
  <td>526 秒 / 34 回</td>
  <td>550 秒 / 34 回</td>
  <td><strong>440 秒 / 26 回</strong></td>
</tr>
</tbody>
</table>

<details><summary>フルサイズで順に見比べる（refactor-dependency-inversion：Opus 5.5 / Gemini 4 Neon）</summary>

**Opus 5.5 — 2026-09-26 (`78feb7c`)**
![refactor-dependency-inversion Opus 5.5 78feb7c](history/2026-09-26-78feb7c/refactor-dependency-inversion/opus-5.5/shipping-ports.drawio.svg)

**Opus 5.5 — 2026-12-05 (PR #25)**
![refactor-dependency-inversion Opus 5.5 PR #25](history/2026-12-05-pr25/refactor-dependency-inversion/opus-5.5/shipping-ports.drawio.svg)

**Opus 5.5 — 2026-12-06 (PR #28 Baseline)**
![refactor-dependency-inversion Opus 5.5 PR #28](history/2026-12-06-pr28-baseline/refactor-dependency-inversion/opus-5.5-high/shipping-ports.drawio.svg)

**Opus 5.5 — 2026-12-06 (PR #29 0 スクリプト・省言語化)**
![refactor-dependency-inversion Opus 5.5 PR #29](history/2026-12-06-pr29-slim-no-script/refactor-dependency-inversion/opus-5.5-high/shipping-ports-refactor.drawio.svg)

**Opus 5.5 — 2026-12-06 (PR #30 手本改善)**
![refactor-dependency-inversion Opus 5.5 PR #30](history/2026-12-06-pr30-polish-samples/refactor-dependency-inversion/opus-5.5-high/shipping-ports.drawio.svg)

**Gemini 4 Neon — 2026-12-05 (PR #25)**
![refactor-dependency-inversion Gemini 4 Neon PR #25](history/2026-12-05-pr25/refactor-dependency-inversion/gemini-4-neon/shipping-ports-before-after.drawio.svg)

**Gemini 4 Neon — 2026-12-06 (PR #28 Baseline)**
![refactor-dependency-inversion Gemini 4 Neon PR #28](history/2026-12-06-pr28-baseline/refactor-dependency-inversion/gemini-4-neon-high/shipping-ports-refactor.drawio.svg)

**Gemini 4 Neon — 2026-12-06 (PR #29 0 スクリプト・省言語化)**
![refactor-dependency-inversion Gemini 4 Neon PR #29](history/2026-12-06-pr29-slim-no-script/refactor-dependency-inversion/gemini-4-neon-high/shipping-ports-refactor.drawio.svg)

**Gemini 4 Neon — 2026-12-06 (PR #30 手本改善)**
![refactor-dependency-inversion Gemini 4 Neon PR #30](history/2026-12-06-pr30-polish-samples/refactor-dependency-inversion/gemini-4-neon-high/shipping-ports-refactor.drawio.svg)

</details>

---

## 改訂ごとのベンチマーク詳細

### 2026-12-06 — 手本サンプル・リファレンス図の改善（PR #30）

- **commit**：`6e4d3b3` / **スキル指紋**：`d2a646bee987` / **保存出力**：[`history/2026-12-06-pr30-polish-samples/`](history/2026-12-06-pr30-polish-samples/)
- **変更内容**（規約の文章は増やさず、モデルが参照する図の手本側のみ改善）：
  - `references/drawio-style/palette.drawio.svg`：基本カードの枠線を仕様どおり `#64717d` へ統一し、淡色スウォッチに `#8a96a3` 枠を付与。
  - `practices/spatial-alignment/spatial-alignment.drawio.svg`：空き枠と重なっていたバイパス注記ラベルを白地の余白帯へ移動。
  - 6 サンプル（`layer-stack-pr` / `refactor-align-outlier` / `before-after-code-layers` / `refactor-remove-duplicate` / `api-before-after` / `test-items-by-layer`）を `ja` / `en` / `zh-CN` すべて同期改訂（重複ヘッダーピル・不要な枠線・重複ラベル・PR #26 の旧凡例帯の撤去、淡色凡例スウォッチの枠線補強、余白調整）。
- **検証条件**：PR #29 と同じ 2 モデル（`opus-5.5-high` / `gemini-4-neon-high`）× 全 3 ケース（各 1 回、3 ケース合算）。

| バリアント | モデル | 合計時間 | 費用 | ツール数 | 出力枚数（計 3 件） | 評価側事後エラー | 主な所見 |
|---|---|---:|---:|---:|---:|---:|---|
| （参考）PR #29 相当 `2-Slim` | Opus 5.5 high | 907 秒 | $4.44 | 85 回 | 3 枚（各 1 枚） | 0 | 省言語化・0 スクリプト移行時点 |
| （参考）PR #29 相当 `2-Slim` | Gemini 4 Neon high | 1,870 秒 | — | 125 回 | 3 枚（各 1 枚） | 0 | 省言語化・0 スクリプト移行時点 |
| **PR #30（手本サンプル改善後）** | **Opus 5.5 high** | **702 秒** | **$3.93** | **70 回** | **3 枚（各 1 枚）** | **0（警告 0）** | 2-Slim 比 時間 −23%・費用 −11%・ツール −18%。`refactor-dependency-inversion` の重複サマリーピルが消失、淡色スウォッチ枠も安定 |
| **PR #30（手本サンプル改善後）** | **Gemini 4 Neon high** | **1,923 秒** | — | **127 回** | **3 枚（各 1 枚）** | **0（警告 0）** | 全件エラー・警告 0、淡色スウォッチ枠も安定。`refactor-dependency-inversion` では上部の要約ピルが残存（未編集の類似サンプル由来とみられる） |

---

### 2026-12-06 — スクリプト撤廃・省言語化（PR #29）

- **commit**：`b8987f3` / **保存出力**：[`history/2026-12-06-pr28-baseline/`](history/2026-12-06-pr28-baseline/)（比較基準）・[`history/2026-12-06-pr29-slim-no-script/`](history/2026-12-06-pr29-slim-no-script/)（`2-Slim`）
- **変更内容**：
  - PR #28 で追加した `scripts/drawio_tool.py`（1,363 行、うち約 730 行がヒューリスティック検査 `check`）と単体テストを削除し、0 スクリプト構成へ移行。
  - 主要 3 ファイル（`SKILL.md` / `references/drawio-style.md` / `references/drawio-workflow.md`）を **306 行 → 120 行（約 −61%）** へ省言語化し、2 倍 PNG の目視確認と手本サンプルへ委ねる構成へ整理。
- **検証条件**：`opus-5.5-high`（Claude Opus 5.5, effort `high`）および `gemini-4-neon-high`（Gemini 4 Neon, effort `high`）× 全 3 ケース（各 1 回、3 ケース合算）。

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

- **判断**：`check` スクリプトを外しても 2 倍 PNG 目視のみで全 18 実行（1-A / 1-B / 2-Slim）エラー 0 であり、省言語化（2-Slim）により 0 スクリプトのまま両モデルで高速化した。重複ピル等の見た目は規約の肥大化ではなく、PR #30 のサンプル手本改善で解消した。

---

### 2026-12-05 — 9 モデル構成への評価更新（PR #25）

- **commit**：`4b95f2d`（merge `77c90ea`） / **スキル指紋**：`a02608a7b585`（PR #20 の構造優先指針反映後、PR #26・PR #28 より前の時点）
- **保存出力**：[`history/2026-12-05-pr25/`](history/2026-12-05-pr25/)（代表 2 モデル抜粋。全 9 モデル出力は [README.md](README.md) を参照）
- **対象モデル**：Claude 4 種（Opus 5.5 / Sonnet 5.5 / Haiku 5.5 / Fable 5.2）、Codex 2 種（GPT-6.2 Astra / Sol）、Gemini 3 種（Gemini 4 Neon / Hydrogen / Carbon）
- **所見**：この時点では Gemini 4 Neon（`aws-infra-change` 2 枚、`design-token-change` 3 枚）や Hydrogen で複数枚出力するケースがあった。PR #28 の「原則 1 枚」指針反映後は全ケース 1 枚へ収束した。

---

### 2026-09-26 — 初期 7 モデル評価（commit `78feb7c`）

- **commit**：`78feb7c`（PR #20 の構造優先指針より前の時点）
- **保存出力**：[`history/2026-09-26-78feb7c/`](history/2026-09-26-78feb7c/)（`opus-5.5` 抜粋、effort `high`、3 ケース合算 846 秒 / $4.07 / 60 回）
- **対象モデル**：Claude 4 種（Opus 5.5 / Sonnet 5 / Haiku 4.5 / Fable 5.1）、Codex 3 種（GPT-6 Astra / Luna / Sol）
