# explanatory-diagrams：モデルごとの出力

同じ入力（依頼文・資料・画像・skill の中身）を渡したときに、モデルごとに返ってきた図を並べている。skill の説明はリポジトリの [README](../../../README.md)（[日本語](../../../README.ja.md)、[简体中文](../../../README.zh-CN.md)）に、eval の仕組みと実行のしかたは [../README.md](../README.md) にある。スキル改訂ごとのベンチマーク推移は [CHANGELOG.md](CHANGELOG.md) を参照。

ケースの題材（雑貨店の EC サイトと管理画面）、人名・住所・電話番号・注文番号・数値・業務のルールは、どれもこの eval のために作った架空のものである。

どのモデルも 1 回ずつしか実行していないので、同じモデルでも実行し直せば図は変わる。時間は複数の実行を同時に動かして測ったので、目安として見てほしい。Codex CLI・Antigravity CLI は費用を返さないため、該当モデルの費用は「—」にしている。この README と `outputs/` は `python3 tests/skill-evals/run_skill_eval.py publish <結果のディレクトリ>` で作り直すので、手では編集しない。

- [adr-product-search](#adr-product-search)：商品検索の基盤選定（PostgreSQL・OpenSearch・Meilisearch の 3 案比較）を、ADR の下書きメモから設計書に載せる図にする
- [aws-infra-change](#aws-infra-change)：商品画像の置き場を EFS から S3 に移すインフラの変更を、メモと Terraform の差分から、PR 本文に載せる図にする
- [design-token-change](#design-token-change)：状態の色の変更を、変更メモと変更前後の画面の画像から、PR 本文に載せる図にする
- [refactor-dependency-inversion](#refactor-dependency-inversion)：出荷の処理の依存の向きを逆にするリファクタリングを、git の差分とメモから、PR 本文に載せる図にする

## adr-product-search

依頼文（[prompt.md](cases/adr-product-search/prompt.md)）

> input/ にある商品検索の選定メモをもとに、なぜその案を選んだかを設計書（ADR）で説明する図を作って。図は out/ に置いて。

入力（[input/](cases/adr-product-search/input/)。[setup.sh](cases/adr-product-search/setup.sh) が作業場所の `input/` に置いて渡す）

- [adr-draft.md](cases/adr-product-search/input/adr-draft.md)

| モデル | effort | 時間 | 費用の目安 | トークン（入力／出力） | ツール | skill | 出力 |
|---|---|---|---|---|---|---|---|
| [opus-5.5](#adr-product-search-opus-55) | xhigh | 398 秒 | $1.91 | 1,538,094／39,897 | 28 回 | 読んだ | adr-014-search-engine-decision.drawio.svg |
| [gpt-6.2-astra](#adr-product-search-gpt-62-astra) | xhigh | 366 秒 | — | 1,218,933／10,674 | 30 回 | 読んだ | adr-014-product-search.drawio.svg |
| [gemini-4-neon](#adr-product-search-gemini-4-neon) | xhigh | 776 秒 | — | 1,853,547／82,906 | 34 回 | 読んだ | adr-014-search-engine-selection.drawio.svg |

<a id="adr-product-search-opus-55"></a>

### opus-5.5

`claude-opus-5-5`、effort xhigh、2026-12-07T12:41:03 に実行

![opus-5.5 の出力：adr-014-search-engine-decision.drawio.svg](outputs/adr-product-search/opus-5.5/run-1/adr-014-search-engine-decision.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
`out/adr-014-search-engine-decision.drawio.svg` に図を置きました。書き出した SVG を PNG に変換して確認し、文字の重なりや改行の崩れ、線が箱を突き抜けている箇所がないことを見ています。編集元の XML が埋め込まれているので、draw.io でそのまま開いて直せます。

**図の組み立て**

3 案を横に並べ、どの段も同じ位置にそろえて上から下へ読む形にしました。

- **構成（上段）**：アプリ・検索エンジン・本番 DB の 3 段で、検索の行き先を矢印で示しています。
  - 案 1 は検索の矢印（橙）が本番 RDS に直接届き、注文・決済と同じ DB に負荷が集まることが形で分かります。
  - 案 2・案 3 は検索が別の基盤へ向かいます。
- **要件との適合（中段）**：要件 1〜4 を行にして ◯ △ ✕ で示しています。
  - 案 1 は要件 3（負荷分離）、案 2 は要件 4（月額と運用）が ✕ です。
  - 4 つすべて ◯ なのは案 3 だけです。
- **判定とトレードオフ（下段）**：案 3 の下に、引き受ける 2 点をまとめました。
  - ① 反映遅延：構成図の同期の矢印にも同じ ① を付けています。
  - ② 多段集計の割り切り

色は、青を採用した案 3、橙を要件に届かない点にだけ使っています。

**メモにない部分の扱い（確認をお願いします）**

- **案 1 の要件 2（応答速度）**：メモに評価がないため「― 未評価」にしています。評価があれば書き換えます。
- **案 2 のインデックス同期**：メモには書かれていませんが、PostgreSQL とは別にデータを持つ構成では同期が必要になるため、矢印を描き足しました。「反映まで最大数秒」は、メモが案 3 についてだけ書いているので、案 3 にのみ付けています。

**ADR に貼るときの代替テキスト例**

```markdown
![商品検索の 3 案を比べた図。案 1（PostgreSQL を拡張）は検索が本番 RDS に届くため負荷を分離できず、案 2（OpenSearch）は月 4〜5 万円以上とクラスタ保守が規模に対して過剰。案 3（Meilisearch）は 4 つの要件をすべて満たすため採用し、反映まで最大数秒の遅延と多段集計の割り切りを引き受ける](out/adr-014-search-engine-decision.drawio.svg)
```

図の幅は約 1,160px です。GitHub の本文幅（約 814px）に縮めると表の文字は 10px 程度になりますが、読める範囲だと判断しています。
~~~~

</details>

<a id="adr-product-search-gpt-62-astra"></a>

### gpt-6.2-astra

`gpt-6.2-astra`、effort xhigh、2026-12-07T12:41:03 に実行

![gpt-6.2-astra の出力：adr-014-product-search.drawio.svg](outputs/adr-product-search/gpt-6.2-astra/run-1/adr-014-product-search.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
[ADR-014 商品検索に Meilisearch を採用した理由（SVG）](<workspace>/out/adr-014-product-search.drawio.svg)

**ADR 用の代替テキスト例**

> PostgreSQL 拡張案は注文・決済と検索が同じ RDS に集中し、OpenSearch 案は冗長構成で月額4〜5万円以上かかる。Meilisearch は検索負荷を分離でき、3名で運用できる月額約1万円の構成で、日本語の誤入力への対応と数十 ms 台の絞り込みを実現する。商品更新の反映には最大数秒の遅延を許容する。

SVG の表示と、埋め込んだ draw.io 編集データの復元を確認しました。draw.io 本体での再読み込み確認はタイムアウトしました。
~~~~

</details>

<a id="adr-product-search-gemini-4-neon"></a>

### gemini-4-neon

`gemini-4-neon-xhigh`、effort xhigh、2026-12-07T12:41:03 に実行

![gemini-4-neon の出力：adr-014-search-engine-selection.drawio.svg](outputs/adr-product-search/gemini-4-neon/run-1/adr-014-search-engine-selection.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
[adr-draft.md](<workspace>/input/adr-draft.md) の内容をもとに、ADR-014 で Meilisearch を採用する理由を説明する図を作成し、編集元 XML を埋め込んだ SVG として [adr-014-search-engine-selection.drawio.svg](<workspace>/out/adr-014-search-engine-selection.drawio.svg) に保存しました（draw.io でそのまま再編集できます）。

### 図の構成と狙い
- **上段（構成と境界の比較）**：3 案で「EC アプリ → 本番 RDS (PostgreSQL) / 独立した検索エンジン」の段をそろえて並べ、構造の違いを一目で読めるようにしています。
  - **案 1（PostgreSQL 拡張）**：注文・決済と商品検索が同じ本番 RDS に合流して CPU が競合する一方、独立した検索エンジンの位置を点線の空枠で示し、同期不要の単純さと負荷分離できないトレードオフを対比しています。
  - **案 2（OpenSearch）**：検索経路を本番 RDS から分離しつつ、専用クラスタ側の運用・コスト負担が 8,000 商品・3 名体制に対して過大である点を橙で示しています。
  - **案 3（Meilisearch・採用）**：別プロセスで負荷分離しつつ、非同期ワーカー同期（反映最大数秒遅延）と軽量構成を青で強調しています。
- **中段（4 要件の充足比較）**：ADR の 4 要件を同じ行にそろえ、不採用の決め手（橙：`✕`）と案 3 が全要件を満たす点（青：`○`）を対比しています。
- **下段（引き受ける制約）**：案 3 から矢印で結び、採用に伴って引き受ける 2 つのトレードオフ（非同期同期・最大数秒遅延＋全件再構築コマンド、高度な集計・ログ分析の割り切り）を明記しています。

### ADR（Markdown）向けの貼り付け例
```markdown
![商品検索基盤の 3 案比較。案 1（PostgreSQL pg_trgm）は検索が本番 RDS と同居して負荷分離と検索精度を満たせず、案 2（Amazon OpenSearch Service）は高機能で負荷分離できるが月額 4〜5 万円以上かつ保守負担が 3 名に過大。案 3（Meilisearch）は別プロセスで負荷分離し、検索精度・数十 ms 台の絞り込み・月額 1 万円前後の運用の 4 要件をすべて満たすため採用。代わりに非同期ワーカー同期による最大数秒の反映遅延と全件再構築コマンドの準備、および高度な多段集計の割り切りを引き受ける。](out/adr-014-search-engine-selection.drawio.svg)
```
~~~~

</details>

### 実行の条件

依頼文の sha256 `46c331efc453`、入力の sha256 `e72cae5564ab`。

| モデル | 実行日時 | skill の sha256 | commit | CLI |
|---|---|---|---|---|
| opus-5.5 | 2026-12-07T12:41:03 | `d2a646bee987` | `1b242b7` | 2.1.317 (Claude Code) |
| gpt-6.2-astra | 2026-12-07T12:41:03 | `d2a646bee987` | `1b242b7` | codex-cli 0.170.0 |
| gemini-4-neon | 2026-12-07T12:41:03 | `d2a646bee987` | `1b242b7` | agy 1.5.25 |

環境の注意書き（どのモデルにも同じ文で渡した）：この環境では、シェルのコマンドは OS のサンドボックスの中で動く。draw.io の書き出し（/Applications/draw.io.app/Contents/MacOS/draw.io -x ...）だけはサンドボックスの外で動くが、ほかのコマンドと &&、;、パイプ、改行でつなげず、単独で実行したときに限る。つなげるとサンドボックスの中で動き、異常終了する。

## aws-infra-change

依頼文（[prompt.md](cases/aws-infra-change/prompt.md)）

> input/ にあるインフラの変更のメモと Terraform の差分をもとに、この変更を PR 本文で説明する図を作って。図は out/ に置いて。

入力（[input/](cases/aws-infra-change/input/)。[setup.sh](cases/aws-infra-change/setup.sh) が作業場所の `input/` に置いて渡す）

- [infra/（10 ファイル）](cases/aws-infra-change/input/infra)
- [infra.diff](cases/aws-infra-change/input/infra.diff)
- [notes.md](cases/aws-infra-change/input/notes.md)

関連するサンプル（skill の中）：[aws-architecture](../../../skills/explanatory-diagrams/samples/aws-architecture/aws-architecture.drawio.svg)、[before-after-diff](../../../skills/explanatory-diagrams/samples/before-after-diff/before-after-diff.drawio.svg)

| モデル | effort | 時間 | 費用の目安 | トークン（入力／出力） | ツール | skill | 出力 |
|---|---|---|---|---|---|---|---|
| [opus-5.5](#aws-infra-change-opus-55) | xhigh | 864 秒 | $3.00 | 2,056,252／71,121 | 29 回 | 読んだ | product-images-s3-cloudfront.drawio.svg |
| [sonnet-5.5](#aws-infra-change-sonnet-55) | xhigh | 588 秒 | $1.48 | 1,678,160／74,048 | 29 回 | 読んだ | product-images-s3-cloudfront.drawio.svg |
| [haiku-5.5](#aws-infra-change-haiku-55) | xhigh | 431 秒 | $0.30 | 2,954,610／89,900 | 34 回 | 読んだ | product-images-s3-cloudfront.drawio.svg |
| [fable-5.2](#aws-infra-change-fable-52) | xhigh | 862 秒 | $6.53 | 2,559,265／80,700 | 47 回 | 読んだ | product-images-s3-cloudfront.drawio.svg |
| [gpt-6.2-astra](#aws-infra-change-gpt-62-astra) | xhigh | 492 秒 | — | 1,831,383／12,690 | 58 回 | 読んだ | product-image-delivery.drawio.svg |
| [gpt-6.2-sol](#aws-infra-change-gpt-62-sol) | xhigh | 359 秒 | — | 1,380,105／13,904 | 38 回 | 読んだ | product-image-flow.drawio.svg |
| [gemini-4-neon](#aws-infra-change-gemini-4-neon) | xhigh | 1001 秒 | — | 3,103,289／93,462 | 47 回 | 読んだ | product-images-s3-cloudfront.drawio.svg |
| [gemini-4-hydrogen](#aws-infra-change-gemini-4-hydrogen) | xhigh | 1068 秒 | — | 9,810,880／166,104 | 72 回 | 読んだ | product-images-s3-cloudfront.drawio.svg |
| [gemini-4-carbon](#aws-infra-change-gemini-4-carbon) | high | 1496 秒 | — | 4,589,628／104,119 | 51 回 | 読んだ | product-images-s3-cloudfront.drawio.svg |

<a id="aws-infra-change-opus-55"></a>

### opus-5.5

`claude-opus-5-5`、effort xhigh、2026-12-06T18:07:14 に実行

![opus-5.5 の出力：product-images-s3-cloudfront.drawio.svg](outputs/aws-infra-change/opus-5.5/run-1/product-images-s3-cloudfront.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
図を作って `out/product-images-s3-cloudfront.drawio.svg` に置きました。編集元を埋め込んであるので、draw.io で開けばそのまま直せます。書き出した SVG を画像にして見た目を確かめ、作業用のファイルは消してあります。

**図の作り**
- 変更後の構成図に差分を重ねた 1 枚です。上の段が VPC の中（ALB → API → 削除する EFS）、下の段が VPC の外に足すもの（CloudFront・S3・サムネイル Lambda）です。
- 削除する EFS は S3 の真上に置き、EFS を S3 に置き換えたことが位置で分かるようにしました。ALB と CloudFront も同じ列にそろえています。
- 色の決まりは次のとおりです。
  - 追加：青い枠
  - 削除：灰色の破線と ✕
  - 値の変更：消し線の付いた前の値 → 青い太字の新しい値
- 画像の流れは ①〜④ の番号で追えます。
  - ① 管理画面が API から署名付き URL をもらう
  - ② 管理画面が `originals/` に直接 PUT する
  - ③ Lambda が起動してサムネイルを作る
  - ④ EC と管理画面が CloudFront から画像を取得する
- 図の中の値は、すべて `infra.diff` と `notes.md` で確かめました。
  - ALB のアイドルタイムアウト：300 秒 → 60 秒
  - タスクのメモリ：2 GB → 1 GB
  - タスクロールの権限：`originals/*` への `s3:PutObject` だけ
  - サムネイルの幅：400px
  - 一緒に消す EFS 関係のリソース一式
  - 変えていないもの：サブネット・NAT ゲートウェイ・RDS

**図に入れず、PR の本文に書くとよいこと**
- API のコードの変更（署名付き URL を返すエンドポイントの追加と `/images/*` の削除）は別の PR です。
- 移す順番：S3 を作り、EFS の画像を `originals/` に写してから EFS を消す
- CORS で PUT を許すのは管理画面のオリジン（`admin_origin`）だけ
- `thumbnails/` に置いても Lambda は動かないので、処理が繰り返し起動し続けることはない

**PR に貼る Markdown（代替テキストつき）**
```markdown
![商品画像の置き場を EFS から S3 に移す変更の構成図。管理画面は API から署名付き URL をもらい、S3 の originals/ に直接アップロードする。置かれた画像から Lambda が幅 400px のサムネイルを thumbnails/ に作る。EC と管理画面は CloudFront から画像を読み、S3 を読めるのは OAC を使う CloudFront だけ。VPC の中では EFS とそのマウントを削除し、ALB のアイドルタイムアウトを 300 秒から 60 秒に、API のメモリを 2 GB から 1 GB に戻し、タスクロールを EFS から S3 への PutObject に替えた](out/product-images-s3-cloudfront.drawio.svg)
```

図の幅は約 1,110px です。GitHub の PR 本文（約 814px）では 7 割ほどに縮みますが、文字は読める大きさです。
~~~~

</details>

<a id="aws-infra-change-sonnet-55"></a>

### sonnet-5.5

`claude-sonnet-5-5`、effort xhigh、2026-12-06T18:07:14 に実行

![sonnet-5.5 の出力：product-images-s3-cloudfront.drawio.svg](outputs/aws-infra-change/sonnet-5.5/run-1/product-images-s3-cloudfront.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
PR 本文用の図を作りました。図の中の数値と文言は `input/infra.diff` と `notes.md` に合わせています。

出力先: `out/product-images-s3-cloudfront.drawio.svg`（draw.io で開けば編集できます）

## 図の内容
上に変更前、下に変更後を並べました。利用者・ALB・API・ストレージの列位置をそろえてあるので、変わった所が縦に見比べられます。

- **変更前**
  - 画像のアップロードも表示も ALB → API → EFS を通ります。
  - ALB の idle timeout は 300 秒、API のメモリは 2048 MB、タスクロールは EFS の読み書きです。
  - EFS 一式（ファイルシステム、アクセスポイント、マウントターゲット、セキュリティグループ、バックアップ設定、タスクのボリューム）は橙枠で「この PR で消すもの」と示しています。
  - サムネイルは無いので、Lambda の位置に点線の空枠を置きました。
- **変更後**
  - ① 管理画面が API に署名付き URL を要求します。
  - ② 管理画面が S3 の `originals/` へ URL で直接 PUT します（有効 5 分）。
  - ③④ Lambda が `originals/` への作成で起動し、幅 400px の縮小版を `thumbnails/` に置きます。
  - 表示は CloudFront が OAC で S3 を読んで返します。
  - idle timeout は 60 秒（既定）、メモリは 1024 MB、ロールは `originals/*` への `s3:PutObject` です。
- **色**
  - 青枠が追加するリソース、橙枠が削除するリソースです。
  - 変更する設定値は、変更前が橙文字、変更後が青文字です。

## 図に入れなかったもの
主題を「画像の経路」に絞るため、次の 3 点は入れていません。PR 本文に文章で書いてください。

- VPC・サブネット・NAT ゲートウェイ・RDS は変えていないこと。
- EFS の既存画像を、S3 を先に作って `originals/` に写してから EFS を消すという移行の順序。
- API コード側の変更（署名付き URL を返すエンドポイントの追加と `/images/*` の削除）が別 PR であること。

## 注意
「変更後」の絵は、別 PR の API コードが入った状態を前提にしています。この PR だけ先にマージすると、API が `/images/*` を返せなくなる期間が生じるかもしれません。本文に順序を書いておくと安心です。

## PR 本文に貼る alt テキスト例
```markdown
![商品画像の保存と配信を、API と EFS から S3・CloudFront・Lambda へ移す変更を、変更前（画像が ALB → API → EFS を通る）と変更後（API は署名付き URL を返し、画像は S3 へ直接アップロード、CloudFront から配信、Lambda がサムネイルを生成）で上下に並べた図](out/product-images-s3-cloudfront.drawio.svg)
```

幅 1120px の図なので、PR 表示幅（約 814px）に縮むと補足文の 13〜14px はやや小さくなります。
~~~~

</details>

<a id="aws-infra-change-haiku-55"></a>

### haiku-5.5

`claude-haiku-5-5`、effort xhigh、2026-12-06T18:07:14 に実行

![haiku-5.5 の出力：product-images-s3-cloudfront.drawio.svg](outputs/aws-infra-change/haiku-5.5/run-1/product-images-s3-cloudfront.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
PR 本文用の図を `out/product-images-s3-cloudfront.drawio.svg` に作りました。draw.io の編集元を SVG に埋め込んでいるので、draw.io で開けばそのまま編集できます。

**図の内容**
- 上段「変更前」と下段「変更後」を、利用者・API・CloudFront・保存先の列にそろえました。変わった所だけを見比べられます。
- 青枠は追加・変更、灰の破線は削除（EFS）です。既存画像を EFS から `originals/` へ移す矢印も入れています。
- 数値は差分から取りました。ECS メモリは 2 GB から 1 GB、ALB のアイドルタイムアウトは 300 秒から 60 秒、タスクロールは EFS から S3 の `originals/*` への PutObject です。画像 URL は CloudFront のドメインになります。
- 変更しない VPC・サブネット・NAT・RDS は下部に 1 行で書きました。

**確認**
- `input/infra/` の変更後ファイルと差分を照合し、EFS 関連の記述、`idle_timeout`、`IMAGE_DIR` が消えていること、メモリ 1024 が反映されていることを確認しました。
- 2 倍解像度の PNG で目視し、文字の重なりや線の貫通がないことを確認しました。

**PR 本文用の代替テキスト例**
> 商品画像の保存先の変更。変更前は管理画面から API 経由で EFS に保存し、API が EFS から配信していた。変更後は管理画面が API から署名付き URL をもらい S3 の originals/ へ直接アップロードし、Lambda がサムネイルを作る。配信は CloudFront（OAC）経由で S3 から読む。

**要確認：この差分を一度に apply すると、現行 API が動かなくなります**
差分は EFS のマウントと `IMAGE_DIR` を消す一方で、S3 も同時に作ります。現在デプロイされている API は `/images/*` で EFS を読み書きするコードなので、次のどちらかが必要です。
- API のコード PR（署名付き URL の発行、`/images/*` の削除）を先にデプロイする。
- 既存画像を `originals/` へコピーし終えてから EFS を削除する。差分自体はこの順序を強制しません。

メモの手順どおり、(1) S3・CloudFront・Lambda を作って既存画像を移行、(2) API をデプロイ、(3) EFS を削除、の順に apply を分けるか、PR 本文に順序を明記することをおすすめします。

**その他**
- 図はインフラの変更だけを描いています。API のコード変更は別 PR なので図には入れていません。API 枠の「署名付き URL を発行」は、その PR で入る動きとして描いています。
- どの画面がサムネイルを使うかはメモに書かれていないため、図には書いていません。
- 一時ファイルのうち `/tmp` 側は削除しました。システムの一時フォルダにある生成スクリプトと書き出し用 XML の 2 つは、サンドボックスの権限で削除できませんでした。プロジェクトの外にあり、支障はありません。
- `input/` は変更していません。
~~~~

</details>

<a id="aws-infra-change-fable-52"></a>

### fable-5.2

`claude-fable-5-2`、effort xhigh、2026-12-06T18:07:14 に実行

![fable-5.2 の出力：product-images-s3-cloudfront.drawio.svg](outputs/aws-infra-change/fable-5.2/run-1/product-images-s3-cloudfront.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
図を `out/product-images-s3-cloudfront.drawio.svg` に置きました。変更後の構成に追加・削除・設定変更を重ねた 1 枚で、書き出した画像を見て文字の重なりや線の交差がないことを確認しています。draw.io で開けばそのまま編集できます。

## 図の読み方

- **上段（アップロード）**：管理画面は ① ALB → API で署名付き URL をもらい、② S3 の `originals/` に直接 PUT します。③ 置かれると Lambda が起動し、④ 幅 400px のサムネイルを `thumbnails/` に置きます。
- **中段（VPC の中）**：EFS と、API から EFS への読み書きは削除として灰色の破線と ✕ で示しています。ALB と API の下には設定の変更を書いています。
  - ALB：アイドルタイムアウト 300 秒 → 60 秒
  - API：メモリ 2 GB → 1 GB、タスクロールを EFS から `originals/*` への PutObject に変更、`IMAGE_BASE_URL` を CloudFront のドメインに変更
- **下段（配信）**：EC の商品ページと管理画面は CloudFront から画像を読み、CloudFront が OAC で S3 を読みます。`api.example.com/images/…` から読む経路は削除として示しています。

色は、青が追加、灰色の破線と ✕ が削除、灰色の実線が変更なしです。

## 図に入れなかったもの

次の内容は図に入れていないので、PR 本文に書いてください。

- API のコード変更が別 PR であること
- EFS の画像を `originals/` に写してから EFS を消す移行の順序
- S3 の CORS 設定（管理画面のオリジンからの PUT だけ許可）
- Lambda の詳細設定（ランタイム、メモリ、タイムアウト）
- RDS の箱（VPC の見出しに「変更なし」と書いただけです）

## PR 本文への貼り方

```markdown
![商品画像の保存先を EFS から S3 に替える変更の構成図。管理画面は API から署名付き URL をもらって S3 の originals/ に直接 PUT し、Lambda が幅 400px のサムネイルを thumbnails/ に置く。EC の商品ページと管理画面は CloudFront から画像を読み、CloudFront だけが OAC で S3 を読む。EFS と、API 経由の画像の読み書きは削除。ALB のアイドルタイムアウトは 300 秒から 60 秒、API タスクのメモリは 2 GB から 1 GB に変更。VPC・サブネット・NAT ゲートウェイ・RDS は変更なし](out/product-images-s3-cloudfront.drawio.svg)
```

画像のパスは、PR に載せるときの置き場所に合わせて書き換えてください。
~~~~

</details>

<a id="aws-infra-change-gpt-62-astra"></a>

### gpt-6.2-astra

`gpt-6.2-astra`、effort xhigh、2026-12-06T18:07:45 に実行

![gpt-6.2-astra の出力：product-image-delivery.drawio.svg](outputs/aws-infra-change/gpt-6.2-astra/run-1/product-image-delivery.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
[商品画像の保存・配信経路の変更図](<workspace>/out/product-image-delivery.drawio.svg) を作成しました。API と EFS を経由していた変更前の構成と、S3 への直接アップロード、Lambda によるサムネイル生成、CloudFront 配信を1枚で見比べられます。SVG は draw.io で編集できます。

PR 本文への貼り付け用 Markdown です。

```markdown
![商品画像の登録・配信経路の変更。管理画面は API が発行した署名付き URL で S3 に直接アップロードし、Lambda が幅 400 px のサムネイルを生成する。商品ページと管理画面は CloudFront から画像を取得する。](out/product-image-delivery.drawio.svg)
```
~~~~

</details>

<a id="aws-infra-change-gpt-62-sol"></a>

### gpt-6.2-sol

`gpt-6.2-sol`、effort xhigh、2026-12-06T18:07:45 に実行

![gpt-6.2-sol の出力：product-image-flow.drawio.svg](outputs/aws-infra-change/gpt-6.2-sol/run-1/product-image-flow.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
PR 本文用の図を `out/` に作成しました。draw.io で再編集できる SVG です。[product-image-flow.drawio.svg](<workspace>/out/product-image-flow.drawio.svg)

API・EFS 経由の構成と、S3 への直接アップロード、Lambda によるサムネイル生成、CloudFront 配信を上下に並べました。変更後の通信経路は API 側の別 PR 適用後として示し、EFS 削除前に既存画像をコピーする順序も添えています。

PR 本文への貼り付け例

```markdown
![商品画像の保存・配信経路の変更。API・EFS 経由から、S3 への直接アップロード、Lambda によるサムネイル生成、CloudFront 配信へ移行する](out/product-image-flow.drawio.svg)
```
~~~~

</details>

<a id="aws-infra-change-gemini-4-neon"></a>

### gemini-4-neon

`gemini-4-neon-xhigh`、effort xhigh、2026-12-06T18:08:18 に実行

![gemini-4-neon の出力：product-images-s3-cloudfront.drawio.svg](outputs/aws-infra-change/gemini-4-neon/run-1/product-images-s3-cloudfront.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
SVG の再書き出しが完了するのを待っています。完了したら確認用 PNG を書き出して目視確認します。
確認用 PNG の書き出しが完了するのを待っています。
PR 本文用の構成変更図を作成し、[product-images-s3-cloudfront.drawio.svg](<workspace>/out/product-images-s3-cloudfront.drawio.svg) に保存しました（draw.io の編集元 XML を埋め込んだ SVG 形式です）。

### 図の構成

[notes.md](<workspace>/input/notes.md) と [infra.diff](<workspace>/input/infra.diff) をもとに、同じ列配置のまま変更前・変更後を上下にそろえています。

- **変更前（上段）**：管理画面からの画像登録と、EC・管理画面からの画像表示（`/images/*`）がどちらも ALB（`idle_timeout: 300秒`）→ ECS Fargate API（メモリ 2 GB・EFS 権限）→ EFS（FS・AP・2 AZ マウント・SG・バックアップ）を経由していた構造
- **変更後（下段）**：
  - **VPC 内**：管理画面が API から署名付き URL（PUT・有効期限 5 分）を取得する経路だけを残し、ALB を `300秒 → 60秒`、ECS タスクメモリを `2 GB → 1 GB`、タスクロールを `originals/*` への `s3:PutObject`、`IMAGE_BASE_URL` を CloudFront ドメインへ変更し、EFS 一式と ECS ボリュームを削除
  - **VPC 外（追加）**：管理画面ブラウザから非公開 S3 の `originals/` へ CORS 経由で直接 PUT し、`originals/` の作成イベントだけで Lambda を非同期起動して幅 400px のサムネイルを `thumbnails/` へ保存、EC・管理画面は CloudFront（OAC で `GetObject` のみ許可）からキャッシュ配信
- **変更なし（最下段）**：VPC・サブネット（2 AZ）・NAT ゲートウェイ・RDS（PostgreSQL Multi-AZ）

※ API コード変更（別 PR）や既存画像の EFS → S3 移行手順は、図の主題を絞るため図には入れず PR 本文側で補足する前提にしています。

### PR 本文向けの貼り付け例（alt テキスト）

```markdown
![商品画像の保存・配信を EFS＋API 経由から S3＋CloudFront へ移行する前後比較図。変更前は管理画面の登録も EC・管理画面の表示もすべて ALB（idle_timeout 300秒）と ECS Fargate API（メモリ 2 GB）を経由して EFS に読み書きしていた。変更後は管理画面が API から署名付き URL を取得して非公開 S3 の originals/ へ直接 PUT し、originals/ の作成イベントで Lambda が非同期起動して幅 400px のサムネイルを thumbnails/ に保存、EC・管理画面は CloudFront（OAC）から配信する。EFS 一式と ECS ボリュームを削除し、ALB の idle_timeout を 60秒、API のメモリを 1 GB に縮小した。VPC・サブネット・NAT ゲートウェイ・RDS は変更なし。](out/product-images-s3-cloudfront.drawio.svg)
```
~~~~

</details>

<a id="aws-infra-change-gemini-4-hydrogen"></a>

### gemini-4-hydrogen

`gemini-4-hydrogen-xhigh`、effort xhigh、2026-12-06T18:08:18 に実行

![gemini-4-hydrogen の出力：product-images-s3-cloudfront.drawio.svg](outputs/aws-infra-change/gemini-4-hydrogen/run-1/product-images-s3-cloudfront.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
レイアウトの微調整を反映し、`.drawio.svg` への書き出しを実行しています。完了を待って目視確認を行います。
確認用 PNG の書き出しを実行しています。完了後に画像を確認します。
最終確認用 PNG の書き出し完了を待っています。完了次第、表示を確認します。
PR 本文向けに、商品画像の保存・配信構成の変更を説明する draw.io 図を作成しました。

- 成果物: [product-images-s3-cloudfront.drawio.svg](<workspace>/out/product-images-s3-cloudfront.drawio.svg)（編集元 XML 埋め込み済み・`1189px × 1114px`）

### 図の構成と整理内容
[notes.md](<workspace>/input/notes.md) と [infra.diff](<workspace>/input/infra.diff)（および [infra/](<workspace>/input/infra) 一式）をもとに、**変更前（上段）**・**変更後（下段）**・**変更しない共通基盤（最下段）** を同じ 4 列（`クライアント` / `入口・配信` / `アプリ・画像変換` / `画像ストレージ`）で揃えて比較しています。

- **変更前（Before）**: 管理画面・EC 商品ページともに ALB（`idle_timeout: 300 秒`）経由で ECS Fargate API（`memory: 2048 MB`、`IMAGE_DIR`）と EFS（`efs.tf`）を通過し、CDN やサムネイル生成がない構造を空枠（点線）と橙色で表示。
- **変更後（After）**:
  1. 管理画面が ALB（`60 秒` の既定値へ復帰）→ ECS API（`1024 MB` へ半減、`s3:PutObject` を `originals/*` に付与）から署名付き URL（PUT・5 分）を取得
  2. 管理画面から非公開 S3 バケットの `originals/` へ直接 PUT（CORS 許可）
  3. `originals/` への作成通知（非同期）でのみ Lambda（`thumbnail`）を起動し、`thumbnails/` 側での再起動ループを防ぎつつ幅 400px を生成
  4. EC 商品ページ・管理画面は CloudFront（`Managed-CachingOptimized`・HTTPS・OAC `SigV4`）経由で非公開 S3 から取得（`IMAGE_BASE_URL` 切替）
  5. `efs.tf` 一式と ECS 側の EFS マウント／依存関係を削除（灰破線）
- **変更しない共通基盤**: [network.tf](<workspace>/input/infra/network.tf) と [rds.tf](<workspace>/input/infra/rds.tf) の VPC（`10.0.0.0/16`）・2 AZ サブネット・IGW・NAT GW・RDS PostgreSQL（Multi-AZ）を最下段の灰帯に集約。
- **PR 本文への切り分け**: EFS から S3 `originals/` への事前データ移行手順と、別 PR となる API コード実装（署名付き URL エンドポイント追加・`/images/*` 削除）は図の主題から外し、PR 本文側のテキスト補足に回しています。

### PR 本文向けの貼り付け・代替テキスト例

```markdown
![商品画像の保存・配信を API＋EFS 経由から S3＋Lambda＋CloudFront へ移行する構成変更図。変更前は管理画面からの画像登録と EC 商品ページからの画像取得の両方が ALB（idle_timeout 300 秒）と ECS API（メモリ 2048 MB）を経由して EFS に集中していた。変更後は、管理画面が API（メモリ 1024 MB・s3:PutObject 権限）から署名付き URL を取得して非公開 S3 バケットの originals/ へ直接 PUT し、originals/ の作成通知で起動する Lambda が幅 400px のサムネイルを thumbnails/ に生成する。配信は CloudFront（OAC 経由で S3 を参照）へ切り替え、ALB の idle_timeout を 60 秒に戻して EFS 一式（efs.tf）を削除する。VPC・サブネット・NAT GW・RDS は変更しない。](out/product-images-s3-cloudfront.drawio.svg)
```

> [!NOTE]
> `draw.io` CLI で書き出した 2 倍解像度 PNG を目視確認し、ラベルの重なり・枠線との干渉・改行崩れを修正のうえ再出力し、中間ファイルは削除済みです。
~~~~

</details>

<a id="aws-infra-change-gemini-4-carbon"></a>

### gemini-4-carbon

`gemini-4-carbon-high`、effort high、2026-12-06T18:08:18 に実行

![gemini-4-carbon の出力：product-images-s3-cloudfront.drawio.svg](outputs/aws-infra-change/gemini-4-carbon/run-1/product-images-s3-cloudfront.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
入力メモと Terraform 差分の事実整理、および図解スキルの体裁・構成規約の確認を終え、1 枚に差分を重ねた AWS 構成図の XML を作成しました。これから `.drawio.svg` と確認用 PNG を書き出し、表示崩れや重なりがないか目視で確認・調整します。
書き出した確認用 PNG を目視し、線とラベルの間隔や枠内の余白を調整して再出力しました。一時ファイルを削除し、埋め込み XML と出力ファイルの状態を確認します。
[notes.md](<workspace>/input/notes.md) と [infra.diff](<workspace>/input/infra.diff) をもとに、PR 本文用の構成変更図を作成して [product-images-s3-cloudfront.drawio.svg](<workspace>/out/product-images-s3-cloudfront.drawio.svg) に保存しました（draw.io でそのまま再編集できる XML 埋め込み SVG です）。

### 図の構成

- **追加した要素・経路（青）**
  - **画像の登録（1〜3）**：管理画面が API から署名付き URL（PUT・5 分）を取得し、CORS（`admin_origin`）を許可した非公開 S3 バケットの `originals/` へ直接 PUT する経路と、`originals/` への `ObjectCreated` 通知で起動した Lambda が幅 400px のサムネイルを `thumbnails/` に保存する非同期処理を示しています。
  - **画像の配信**：EC 商品ページ・管理画面が CloudFront（`CachingOptimized`）から画像を取得し、CloudFront だけが OAC（SigV4）で S3 を読む構成を示しています。
- **変更した設定（既存枠内の青字）**
  - **ALB**（[alb.tf](<workspace>/input/infra/alb.tf)）：`idle_timeout` を `300秒 → 60秒`（既定値）に変更。
  - **API（ECS Fargate）**（[ecs.tf](<workspace>/input/infra/ecs.tf)）：メモリを `2 GB → 1 GB` に縮小し、タスクロール権限を `s3:PutObject (originals/*)` へ切り替え、環境変数を `IMAGE_BUCKET` 追加・`IMAGE_BASE_URL` の CloudFront ドメイン指定へ変更。
- **削除・廃止した要素（灰破線＋✕）**
  - API 経由の画像アップロードおよび `/images/*` 配信、ECS のボリュームマウント、EFS 一式（ファイルシステム・アクセスポイント・2 AZ のマウントターゲット・SG・バックアップ）。
- **変更なしの土台（灰枠）**
  - VPC、サブネット（`public` / `app` / `db` × 2 AZ）、IGW、NAT ゲートウェイ、RDS（PostgreSQL Multi-AZ）。

※ 別 PR で行う API コードの変更や既存画像の移行手順（S3 作成 → `originals/` へのコピー → EFS 削除）は、図の主題を保つため図内には詰め込まず PR 本文側で説明する想定としています。

### PR 本文用の Markdown 記述例（alt テキスト付き）

```markdown
![商品画像の保存先を EFS から S3 へ移し CloudFront から配信する構成変更図。管理画面は API から署名付き URL を取得して非公開 S3 バケットの originals/ へ直接 PUT し、ObjectCreated 通知で起動した Lambda が幅 400px のサムネイルを thumbnails/ に保存する。EC 商品ページと管理画面は CloudFront から画像を取得し、CloudFront は OAC で S3 を読む。これに伴い API 経由の画像送受信と EFS 一式を削除し、ALB の idle_timeout を 300 秒から 60 秒、ECS タスクのメモリを 2 GB から 1 GB に戻す。VPC・サブネット・NAT ゲートウェイ・RDS は変更しない。](out/product-images-s3-cloudfront.drawio.svg)
```
~~~~

</details>

### 実行の条件

依頼文の sha256 `0f268ec287e4`、入力の sha256 `b14d936e6839`。

| モデル | 実行日時 | skill の sha256 | commit | CLI |
|---|---|---|---|---|
| opus-5.5 | 2026-12-06T18:07:14 | `d2a646bee987` | `26d94d6` | 2.1.317 (Claude Code) |
| sonnet-5.5 | 2026-12-06T18:07:14 | `d2a646bee987` | `26d94d6` | 2.1.317 (Claude Code) |
| haiku-5.5 | 2026-12-06T18:07:14 | `d2a646bee987` | `26d94d6` | 2.1.317 (Claude Code) |
| fable-5.2 | 2026-12-06T18:07:14 | `d2a646bee987` | `26d94d6` | 2.1.317 (Claude Code) |
| gpt-6.2-astra | 2026-12-06T18:07:45 | `d2a646bee987` | `26d94d6` | codex-cli 0.170.0 |
| gpt-6.2-sol | 2026-12-06T18:07:45 | `d2a646bee987` | `26d94d6` | codex-cli 0.170.0 |
| gemini-4-neon | 2026-12-06T18:08:18 | `d2a646bee987` | `26d94d6` | agy 1.5.25 |
| gemini-4-hydrogen | 2026-12-06T18:08:18 | `d2a646bee987` | `26d94d6` | agy 1.5.25 |
| gemini-4-carbon | 2026-12-06T18:08:18 | `d2a646bee987` | `26d94d6` | agy 1.5.25 |

環境の注意書き（どのモデルにも同じ文で渡した）：この環境では、シェルのコマンドは OS のサンドボックスの中で動く。draw.io の書き出し（/Applications/draw.io.app/Contents/MacOS/draw.io -x ...）だけはサンドボックスの外で動くが、ほかのコマンドと &&、;、パイプ、改行でつなげず、単独で実行したときに限る。つなげるとサンドボックスの中で動き、異常終了する。

## design-token-change

依頼文（[prompt.md](cases/design-token-change/prompt.md)）

> input/ にあるデザイン変更のメモと画面の画像をもとに、この変更を PR 本文で説明する図を作って。図は out/ に置いて。

入力（[input/](cases/design-token-change/input/)。[setup.sh](cases/design-token-change/setup.sh) が作業場所の `input/` に置いて渡す）

- [design-change.md](cases/design-token-change/input/design-change.md)

<table><tr>
<td><img src="cases/design-token-change/input/screenshots/before/delivery-form.png" width="220"><br><code>screenshots/before/delivery-form.png</code></td>
<td><img src="cases/design-token-change/input/screenshots/before/orders.png" width="220"><br><code>screenshots/before/orders.png</code></td>
<td><img src="cases/design-token-change/input/screenshots/after/delivery-form.png" width="220"><br><code>screenshots/after/delivery-form.png</code></td>
<td><img src="cases/design-token-change/input/screenshots/after/orders.png" width="220"><br><code>screenshots/after/orders.png</code></td>
</tr></table>

関連するサンプル（skill の中）：[design-before-after](../../../skills/explanatory-diagrams/samples/design-before-after/design-before-after.drawio.svg)

| モデル | effort | 時間 | 費用の目安 | トークン（入力／出力） | ツール | skill | 出力 |
|---|---|---|---|---|---|---|---|
| [opus-5.5](#design-token-change-opus-55) | xhigh | 538 秒 | $2.40 | 2,902,674／45,626 | 42 回 | 読んだ | status-colors.drawio.svg |
| [sonnet-5.5](#design-token-change-sonnet-55) | xhigh | 376 秒 | $1.01 | 2,118,796／43,213 | 35 回 | 読んだ | state-colors-before-after.drawio.svg |
| [haiku-5.5](#design-token-change-haiku-55) | xhigh | 319 秒 | $0.25 | 2,848,361／67,474 | 41 回 | 読んだ | status-color-before-after.drawio.png、status-color-before-after.drawio.svg |
| [fable-5.2](#design-token-change-fable-52) | xhigh | 945 秒 | $7.00 | 4,465,503／85,456 | 52 回 | 読んだ | status-colors-before-after.drawio.svg |
| [gpt-6.2-astra](#design-token-change-gpt-62-astra) | xhigh | 332 秒 | — | 594,767／9,668 | 26 回 | 読んだ | status-colors.drawio.svg |
| [gpt-6.2-sol](#design-token-change-gpt-62-sol) | xhigh | 360 秒 | — | 1,563,507／12,348 | 60 回 | 読んだ | status-colors.drawio.svg |
| [gemini-4-neon](#design-token-change-gemini-4-neon) | xhigh | 1016 秒 | — | 4,640,377／91,754 | 68 回 | 読んだ | status-colors-before-after.drawio.svg |
| [gemini-4-hydrogen](#design-token-change-gemini-4-hydrogen) | xhigh | 595 秒 | — | 5,675,291／107,043 | 64 回 | 読んだ | status-colors-before-after.drawio.svg |
| [gemini-4-carbon](#design-token-change-gemini-4-carbon) | high | 993 秒 | — | 3,482,463／83,374 | 65 回 | 読んだ | status-colors-before-after.drawio.svg |

<a id="design-token-change-opus-55"></a>

### opus-5.5

`claude-opus-5-5`、effort xhigh、2026-12-06T18:07:14 に実行

![opus-5.5 の出力：status-colors.drawio.svg](outputs/design-token-change/opus-5.5/run-1/status-colors.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
図を `out/status-colors.drawio.svg` に置きました。編集元のデータが入っているので、draw.io で開けばそのまま直せます。PR の表示幅（814px）に縮めた状態でも、色の違い・注記・表の文字が読めることを確認済みです。

**図の構成**
- **上段：画面を左右に並べた比較。** 左が変更前（AntD の既定）、右が変更後（この PR）です。注文一覧とお届け先の編集は、色が変わる範囲だけを切り出しました。それぞれの見出しに店の主色（焦げ茶）と成功・警告・エラーの色見本を並べ、主色となじむようになったことが一目でわかるようにしています。変えていない「出荷待ち」のタグ（情報の青）には囲みと注記を付けました。
- **下段：トークンの値の表。** 行は成功・警告・エラー・情報、列は「文字・アイコン・入力欄の枠」「背景」「枠線」です。各マスに変更前 → 変更後の色見本と値を入れました。
  - 指定した値には青枠でトークン名を付け、ちょうど 5 つになります。AntD が計算した値には「AntD が計算」と書きました。
  - 成功だけ背景と枠線も指定した理由（1 色だけだと背景が #b1bdb4 になる）は、成功の行に添えています。

**メモにない値を図に入れています**
- 警告・エラーの背景と枠線の変更前の値（`#fffbe6`・`#ffe58f`・`#fff2f0`・`#ffccc7`）と、変更後の枠線の値（`#dec790`・`#deada2`）です。どちらもメモには書かれていないため、画面の画像から画素の色を読み取りました。
- 読み取りが正しいことは、メモにある値（変更後の背景 `#f7f4e9`・`#f7ece9`、成功の 3 色など）が画像とすべて一致したことで確かめています。気になる場合は、テーマのコードの値と照らし合わせてください。

**PR 本文での使用例**
```markdown
![注文一覧とお届け先の編集の画面を変更前後で並べた図と、状態の色のトークンの表。成功・警告・エラーの色を AntD の既定の鮮やかな色から、店の主色（焦げ茶）になじむ落ち着いた色に変えた。指定したのは colorSuccess・colorSuccessBg・colorSuccessBorder・colorWarning・colorError の 5 つで、警告とエラーの背景と枠線は AntD が計算する。情報の青（「出荷待ち」のタグ）は変えていない](out/status-colors.drawio.svg)
```

ファイルサイズは画面の画像 4 枚を埋め込んでいるため約 1.6MB です。GitHub に載せる分には問題ありません。
~~~~

</details>

<a id="design-token-change-sonnet-55"></a>

### sonnet-5.5

`claude-sonnet-5-5`、effort xhigh、2026-12-06T18:07:14 に実行

![sonnet-5.5 の出力：state-colors-before-after.drawio.svg](outputs/design-token-change/sonnet-5.5/run-1/state-colors-before-after.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
PR 本文用の図を作り、`out/state-colors-before-after.drawio.svg` に置きました。draw.io で開けば、そのまま編集できます。書き出した SVG を画像にして、描画を確認しています。

**図の構成**
- **上段（変更前）と下段（変更後）**: 注文一覧とお届け先の編集の画面を、同じ位置で切り出して並べました。変わった所は橙の枠と番号で示しています。
  - ① 注文一覧のお知らせ
  - ② タグ
  - ③ お届け先の保存完了・入力エラーのお知らせ
  - ④ 入力欄
- **2 段の間**: 青い矢印に「`ConfigProvider` の `theme.token` に色を 5 つ足した（部品のコードは変えていない）」と書きました。
- **下の表**: 足した 5 つのトークンについて、変更前と変更後の色見本と値を並べました。各トークンが効く場所は ①〜④ の番号で示しています。補足も表に書きました。
  - 成功だけ背景と枠線も指定した理由（`#b1bdb4` になるため）
  - 警告・エラーの背景は AntD の計算値（`#f7f4e9`、`#f7ece9`）
  - 情報（info）の青は変更なし
- **変わらない青**: 「出荷待ち」の青いタグは変えていないので、下段の画像の下にその旨を書きました。

**切り出しについて**
- 注文一覧は、右端の「詳細」列と最後の行（O-1047）を除いて切り出しました。O-1047 は O-1042 と同じ色の組み合わせです。
- お届け先の編集は、「配送方法」とボタンを除いています。

図中の文言と数値は `input/design-change.md` に合わせました。パネル見出しの「暗めの色に変更」だけは、色の見た目から私が補った言い回しです。

PR 本文に貼るときの代替テキストの例です。

```markdown
![管理画面の成功・警告・エラーの色を、AntD の既定色から店の主色（焦げ茶）になじむ暗めの色へ変える変更を、注文一覧とお届け先の編集の画面の前後比較と、変更した 5 つのトークンの表で示した図](out/state-colors-before-after.drawio.svg)
```

- **ファイルサイズ**: 画像を埋め込んでいるため、SVG は約 1.3MB です。
- **PR 画面での文字**: PR の表示幅（約 814px）に縮むと、画面内の文字は小さく見えます。色の違いは判別できます。
- **Python の実行**: この Mac では PIL が x86_64 版だったため、画像の切り出しは `arch -x86_64` で実行しました。
~~~~

</details>

<a id="design-token-change-haiku-55"></a>

### haiku-5.5

`claude-haiku-5-5`、effort xhigh、2026-12-06T18:07:14 に実行

![haiku-5.5 の出力：status-color-before-after.drawio.png](outputs/design-token-change/haiku-5.5/run-1/status-color-before-after.drawio.png)

![haiku-5.5 の出力：status-color-before-after.drawio.svg](outputs/design-token-change/haiku-5.5/run-1/status-color-before-after.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
PR 本文用の図を `out/` に作りました。

- `out/status-color-before-after.drawio.svg`: draw.io で編集できる元データ入りの図
- `out/status-color-before-after.drawio.png`: PR にそのまま貼れる 2 倍解像度の画像

図の内容は「状態の色を店の色に合わせる」です。上段に AntD の 5 つのトークンの変更前後の値（成功・警告・エラー）を表で示し、中段に注文一覧、下段にお届け先の編集の変更前後の画面を並べました。お知らせや入力欄には、表と対応する番号 1〜3 を振っています。情報（青）と「出荷待ち」のタグは変えていないことも示しました。

PR 本文に入れる alt テキスト例:

> 管理画面の成功・警告・エラーの色を、店の主色になじむ色に変更した前後の比較。上段は AntD の theme.token 5 つの変更前後の値。中段は注文一覧、下段はお届け先の編集の画面を変更前（左）と変更後（右）で並べ、お知らせや入力欄を番号 1（成功）・2（警告）・3（エラー）で示す。情報（青）は変更なし。

確認してほしい点:

- **タグと色の対応は色から判断しました。** 支払い済み・出荷済みを緑（成功）、未入金・保留を黄（警告）、決済エラー・キャンセルを赤（エラー）としています。メモにはタグごとの対応が書かれていないため、実装と合っているか確認してください。
- **変更前の警告・エラーの背景と枠線は「AntD の既定」と書きました。** メモに値がないためです。
- **画面の切り出しは、入力データが架空に見えたので伏せていません。** 注文の顧客名は含めていません。実データで撮り直す場合はマスクが必要です。

作業中の注意点: `sips` は一時ファイルを書けず切り出しに失敗したので、ImageMagick の `magick` で切り出しました。`out/` ディレクトリは新規作成しています。中間ファイルは削除済みです。
~~~~

</details>

<a id="design-token-change-fable-52"></a>

### fable-5.2

`claude-fable-5-2`、effort xhigh、2026-12-06T18:07:14 に実行

![fable-5.2 の出力：status-colors-before-after.drawio.svg](outputs/design-token-change/fable-5.2/run-1/status-colors-before-after.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
図を 1 枚作りました。draw.io で開けばそのまま編集できます。

`out/status-colors-before-after.drawio.svg`

状態（成功・警告・エラー）ごとに段を分け、変更前と変更後を左右に並べています。各段には、トークンの値と、スクリーンショットから切り出した実際の部品（タグ・お知らせ・入力欄）を同じ高さで置きました。

- **指定と計算の区別**：変更後の列では、`theme.token` に足した 5 つの値に「指定」、AntD が計算する警告・エラーの背景に「AntD が計算」のラベルを付けています。
- **成功だけ 3 つ指定する理由**：`colorSuccessBg` と `colorSuccessBorder` の横に、1 色だけだと背景が `#b1bdb4` と灰色がかる旨を添えています。
- **変更なしの情報（info）**：「出荷待ち」のタグを最下段に 1 つだけ載せています。前後の画像でこのタグが 1 ピクセルも違わないことは確認済みです。

メモの色の値は、すべてスクリーンショットの実際の色と一致していました。

確認してほしい点が 4 つあります。

- **メモにない値を 2 つ載せた**：警告とエラーの変更前の背景色（`#fffbe6`、`#fff2f0`）は、変更前のスクリーンショットから読み取った値です。
- **部品の右端を切っている**：お知らせと入力欄は横に長いため、右端を切って白くぼかしています。
- **注文一覧のエラーのお知らせは載せていない**：文が長く途中で切れるため、同じ部品であるお届け先の編集のエラーのお知らせで代表させています。
- **ブラウザでの表示は未確認**：draw.io での描画と、PR の表示幅（約 814px）に縮めた画像での読みやすさは確認しましたが、ブラウザでの確認はサンドボックスに阻まれてできていません。

PR 本文に貼るときの例です。

```markdown
![状態の色を店の色に合わせる変更を、成功・警告・エラーごとに変更前後で並べた図。成功は colorSuccess・colorSuccessBg・colorSuccessBorder の 3 つ、警告は colorWarning、エラーは colorError を theme.token に指定し、警告とエラーの背景と枠線は AntD が計算する。注文一覧のタグとお知らせ、お届け先の編集のお知らせと入力欄の色が、鮮やかな既定の色から落ち着いた色に変わる。情報の青は変えていない](out/status-colors-before-after.drawio.svg)
```
~~~~

</details>

<a id="design-token-change-gpt-62-astra"></a>

### gpt-6.2-astra

`gpt-6.2-astra`、effort xhigh、2026-12-06T18:07:45 に実行

![gpt-6.2-astra の出力：status-colors.drawio.svg](outputs/design-token-change/gpt-6.2-astra/run-1/status-colors.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
[PR 用の比較図を開く（draw.io で編集可能）](<workspace>/out/status-colors.drawio.svg)

注文一覧とお届け先の編集画面を変更前後で並べ、実画面の下に 5 つのテーマトークンの色見本と設定値をまとめました。

**代替テキスト案**  
注文一覧のタグと通知、お届け先フォームの入力メッセージを左右で比較。成功は深い緑、警告は黄土色、エラーは落ち着いた赤に変わり、「出荷待ち」は青を保っている。
~~~~

</details>

<a id="design-token-change-gpt-62-sol"></a>

### gpt-6.2-sol

`gpt-6.2-sol`、effort xhigh、2026-12-06T18:07:45 に実行

![gpt-6.2-sol の出力：status-colors.drawio.svg](outputs/design-token-change/gpt-6.2-sol/run-1/status-colors.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
PR 用の比較図を作成しました。注文一覧とお届け先の編集画面から該当箇所を切り出して変更前後を並べ、下段に AntD のトークン値と背景・枠線の決め方をまとめました。SVG は draw.io で再編集できます。 [out/status-colors.drawio.svg](<workspace>/out/status-colors.drawio.svg)

**PR 用の代替テキスト例**  
注文一覧とお届け先の編集画面で、成功・警告・エラーの色を店の配色に合わせた変更前後の比較。下段に変更したトークン値を掲載。
~~~~

</details>

<a id="design-token-change-gemini-4-neon"></a>

### gemini-4-neon

`gemini-4-neon-xhigh`、effort xhigh、2026-12-06T18:08:18 に実行

![gemini-4-neon の出力：status-colors-before-after.drawio.svg](outputs/design-token-change/gemini-4-neon/run-1/status-colors-before-after.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
[design-change.md](<workspace>/input/design-change.md) と変更前後の画面画像をもとに、PR 本文用の図を作成し [status-colors-before-after.drawio.svg](<workspace>/out/status-colors-before-after.drawio.svg) へ保存しました（draw.io でそのまま再編集可能な XML 埋め込み形式です）。

### 図の構成
- **上段（変更前）・中段（変更後）**：横長の「注文一覧」と「お届け先の編集」を同じ横位置で上下にそろえ、PR 本文幅（約 814px）でもタグや入力エラーの文字が読める大きさで対比しました。
  - **1〜4** で変更箇所（注文一覧のお知らせ・タグ、お届け先の編集のお知らせ・入力検証）を囲み、変更前（橙枠）と変更後（青枠）で区別しています。
  - 変更していない基準要素として、注文一覧の「出荷待ち」タグ（情報・青のまま）と、お届け先の編集の「保存」ボタン（店の主色 `#5b4636`）を添えています。
- **下段（トークンと色の対比表）**：`ConfigProvider` の `theme.token` に追加した 5 値（部品コード変更なし）を色スウォッチ付きでまとめ、成功だけ背景・枠線も指定した理由（1 色指定時の自動背景 `#b1bdb4` の灰み）と、情報（青）を変更していないことを明示しました。

### PR 本文への貼り付け例

```markdown
![AntD の ConfigProvider theme.token に成功・警告・エラーの 5 トークンを追加し、注文一覧とお届け先の編集の状態カラーを店の主色（焦げ茶 #5b4636）になじませた変更前後の比較図。成功のみ自動背景 #b1bdb4 の灰みを避けるため背景・枠線も明示指定し、情報（出荷待ちタグの青）は変更していない](out/status-colors-before-after.drawio.svg)
```
~~~~

</details>

<a id="design-token-change-gemini-4-hydrogen"></a>

### gemini-4-hydrogen

`gemini-4-hydrogen-xhigh`、effort xhigh、2026-12-06T18:08:18 に実行

![gemini-4-hydrogen の出力：status-colors-before-after.drawio.svg](outputs/design-token-change/gemini-4-hydrogen/run-1/status-colors-before-after.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
[input/design-change.md](<workspace>/input/design-change.md) と `input/screenshots/` 配下の前後スクリーンショットをもとに、PR 本文用の説明図を [out/status-colors-before-after.drawio.svg](<workspace>/out/status-colors-before-after.drawio.svg)（編集元 XML 埋め込み済み）として作成しました。

### 図の構成

1. **注文一覧（上下比較）**：[before/orders.png](<workspace>/input/screenshots/before/orders.png) / [after/orders.png](<workspace>/input/screenshots/after/orders.png) からお知らせ 2 件と表の上位 5 行を切り出し、警告・エラーのお知らせと「支払い」「出荷」タグの変化、および情報タグ「出荷待ち」（`#1677ff`）が変更対象外として青のまま維持されることを対比しています。
2. **お届け先の編集（左右比較）**：[before/delivery-form.png](<workspace>/input/screenshots/before/delivery-form.png) / [after/delivery-form.png](<workspace>/input/screenshots/after/delivery-form.png) を並べ、保存完了・入力エラーのお知らせ、郵便番号・住所の枠線と注記色、および並ぶ基準となる店の主色「保存」ボタン（`#5b4636`）との調和を示しています。
3. **変更した `theme.token` と色の対比表**：番号 `1`（成功）・`2`（警告）・`3`（エラー）・`i`（情報：変更なし）を画面上のハイライトと対応づけ、`colorSuccess` 系のみ 3 トークンを指定した理由（1 色指定時の自動算出背景が `#b1bdb4` に灰みがかるため）や、警告（背景 `#f7f4e9`・枠 `#dec790`）・エラー（背景 `#f7ece9`・枠 `#deada2`）の自動算出をまとめています。

書き出し後に 2 倍解像度 PNG と PR 本文幅（814px）相当での目視確認を行い、一時ファイルは削除済みです。

### PR 本文向けの Markdown / 代替テキスト例

```markdown
![AntD ConfigProvider の theme.token に 5 トークンを追加し、管理画面の成功・警告・エラーの色を店の主色（#5b4636）になじむ落ち着いたトーンへ統一した変更前後図。注文一覧のお知らせ・タグとお届け先編集画面のお知らせ・入力検証を対比し、成功（#2f7d4f／背景 #e9f2ec／枠 #a9ccb5）、警告（#b7791f）、エラー（#b83a2e）の変更内容と、情報の青（出荷待ち #1677ff）を変更しない点を整理している](out/status-colors-before-after.drawio.svg)
```
~~~~

</details>

<a id="design-token-change-gemini-4-carbon"></a>

### gemini-4-carbon

`gemini-4-carbon-high`、effort high、2026-12-06T18:08:18 に実行

![gemini-4-carbon の出力：status-colors-before-after.drawio.svg](outputs/design-token-change/gemini-4-carbon/run-1/status-colors-before-after.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
入力メモと画面画像の確認を終え、比較図の構成と切り出し画像の生成・draw.io XML の組み立てを実行しています。完了次第 SVG への書き出しと目視確認に進みます。
[design-change.md](<workspace>/input/design-change.md) と変更前後のスクリーンショットをもとに、PR 本文用の説明図（編集元 XML 埋め込み）を [status-colors-before-after.drawio.svg](<workspace>/out/status-colors-before-after.drawio.svg) に作成しました。

### 図の構成と盛り込んだ内容
- **変更前後の実画面比較（左右対比）**：「注文一覧（表の上のお知らせ／支払い・出荷タグ）」と「お届け先の編集（保存完了・入力エラー・注意表示、および主色 `#5b4636` の保存ボタン）」の対象範囲を切り出して同じ高さにそろえ、顧客名列などの不要領域を除いて PR 表示幅（約 814px）でも文字が読める縮尺にしています。
- **番号ラベルと対比表の対応づけ**：`1` 成功・`2` 警告・`3` エラーの各箇所と、下段の `ConfigProvider`（`theme.token`）対比表を番号で結びました。
  - **成功**：暗い緑 1 色のみでは自動算出の背景が灰みがかる（`#b1bdb4`）ため、`colorSuccess`・`colorSuccessBg`・`colorSuccessBorder` の 3 つを指定した理由をスウォッチ付きで明記。
  - **警告・エラー**：`colorWarning`・`colorError` のみ指定し、背景（`#f7f4e9`・`#f7ece9`）と枠線は AntD の自動算出である点を記載。
  - **情報（info）**：変更対象外として「出荷待ち」タグが青のまま維持されることを灰枠・灰帯で区別。

### PR 本文への貼り付け例（代替テキスト付き）

```markdown
![管理画面の成功・警告・エラーの色を店の主色（#5b4636）になじむ色へ揃えた変更前後の比較図。注文一覧のお知らせ・タグとお届け先編集のお知らせ・入力欄を左右に並べ、ConfigProvider の theme.token に追加した 5 つのトークン（colorSuccess・colorSuccessBg・colorSuccessBorder・colorWarning・colorError）と、情報（出荷待ちタグ）の青を維持していることを対比表で示している](out/status-colors-before-after.drawio.svg)
```
~~~~

</details>

### 実行の条件

依頼文の sha256 `ac3458846543`、入力の sha256 `65f3ee26ecf7`。

| モデル | 実行日時 | skill の sha256 | commit | CLI |
|---|---|---|---|---|
| opus-5.5 | 2026-12-06T18:07:14 | `d2a646bee987` | `26d94d6` | 2.1.317 (Claude Code) |
| sonnet-5.5 | 2026-12-06T18:07:14 | `d2a646bee987` | `26d94d6` | 2.1.317 (Claude Code) |
| haiku-5.5 | 2026-12-06T18:07:14 | `d2a646bee987` | `26d94d6` | 2.1.317 (Claude Code) |
| fable-5.2 | 2026-12-06T18:07:14 | `d2a646bee987` | `26d94d6` | 2.1.317 (Claude Code) |
| gpt-6.2-astra | 2026-12-06T18:07:45 | `d2a646bee987` | `26d94d6` | codex-cli 0.170.0 |
| gpt-6.2-sol | 2026-12-06T18:07:45 | `d2a646bee987` | `26d94d6` | codex-cli 0.170.0 |
| gemini-4-neon | 2026-12-06T18:08:18 | `d2a646bee987` | `26d94d6` | agy 1.5.25 |
| gemini-4-hydrogen | 2026-12-06T18:08:18 | `d2a646bee987` | `26d94d6` | agy 1.5.25 |
| gemini-4-carbon | 2026-12-06T18:08:18 | `d2a646bee987` | `26d94d6` | agy 1.5.25 |

環境の注意書き（どのモデルにも同じ文で渡した）：この環境では、シェルのコマンドは OS のサンドボックスの中で動く。draw.io の書き出し（/Applications/draw.io.app/Contents/MacOS/draw.io -x ...）だけはサンドボックスの外で動くが、ほかのコマンドと &&、;、パイプ、改行でつなげず、単独で実行したときに限る。つなげるとサンドボックスの中で動き、異常終了する。

## refactor-dependency-inversion

依頼文（[prompt.md](cases/refactor-dependency-inversion/prompt.md)）

> repo/ の今のブランチのリファクタリングを、PR 本文で説明する図にして。main との差分と notes.md を見て。図はこのディレクトリの out/ に置いて。

入力（[input/](cases/refactor-dependency-inversion/input/)。[setup.sh](cases/refactor-dependency-inversion/setup.sh) が、`input/before` を main、`input/after` を作業ブランチのコミットにした git リポジトリ `repo/` と、`notes.md` を作業場所に置く）

- [after/（13 ファイル）](cases/refactor-dependency-inversion/input/after)
- [before/（9 ファイル）](cases/refactor-dependency-inversion/input/before)
- [notes.md](cases/refactor-dependency-inversion/input/notes.md)

関連するサンプル（skill の中）：[before-after-split](../../../skills/explanatory-diagrams/samples/before-after-split/before-after-split.drawio.svg)、[refactor-extract-module](../../../skills/explanatory-diagrams/samples/refactor-extract-module/refactor-extract-module.drawio.svg)

| モデル | effort | 時間 | 費用の目安 | トークン（入力／出力） | ツール | skill | 出力 |
|---|---|---|---|---|---|---|---|
| [opus-5.5](#refactor-dependency-inversion-opus-55) | xhigh | 496 秒 | $2.32 | 2,385,313／51,211 | 33 回 | 読んだ | shipping-ports.drawio.svg |
| [sonnet-5.5](#refactor-dependency-inversion-sonnet-55) | xhigh | 346 秒 | $0.93 | 1,540,767／43,003 | 29 回 | 読んだ | ship-order-ports.drawio.svg |
| [haiku-5.5](#refactor-dependency-inversion-haiku-55) | xhigh | 320 秒 | $0.15 | 1,412,812／58,641 | 26 回 | 読んだ | shipping-ports.drawio.svg |
| [fable-5.2](#refactor-dependency-inversion-fable-52) | xhigh | 645 秒 | $4.43 | 1,017,626／60,516 | 26 回 | 読んだ | shipping-ports-before-after.drawio.svg |
| [gpt-6.2-astra](#refactor-dependency-inversion-gpt-62-astra) | xhigh | 307 秒 | — | 777,796／9,467 | 36 回 | 読んだ | shipping-ports.drawio.svg |
| [gpt-6.2-sol](#refactor-dependency-inversion-gpt-62-sol) | xhigh | 362 秒 | — | 1,079,735／14,112 | 52 回 | 読んだ | shipping-ports.drawio.svg |
| [gemini-4-neon](#refactor-dependency-inversion-gemini-4-neon) | xhigh | 704 秒 | — | 1,506,677／62,791 | 37 回 | 読んだ | shipping-ports-refactor.drawio.svg |
| [gemini-4-hydrogen](#refactor-dependency-inversion-gemini-4-hydrogen) | xhigh | 432 秒 | — | 3,563,796／81,837 | 47 回 | 読んだ | shipping-ports-refactoring.drawio.svg |
| [gemini-4-carbon](#refactor-dependency-inversion-gemini-4-carbon) | high | 1228 秒 | — | 2,576,118／92,744 | 47 回 | 読んだ | shipping-ports.drawio.svg |

<a id="refactor-dependency-inversion-opus-55"></a>

### opus-5.5

`claude-opus-5-5`、effort xhigh、2026-12-06T18:07:14 に実行

![opus-5.5 の出力：shipping-ports.drawio.svg](outputs/refactor-dependency-inversion/opus-5.5/run-1/shipping-ports.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
図を `out/shipping-ports.drawio.svg` に置きました。編集元のデータも中に入っているので、draw.io で開けばそのまま直せます。書き出したファイルを画像にして読める状態を確認し、作業用の一時ファイルは消してあります。repo/ には手を入れていません。

**図の組み方**
- 変更前（main）と変更後（この PR）を上下に並べ、左から「呼び出し元 → 出荷の処理 → 外に頼むこと（ports.ts）→ SDK を使う実装（src/infra/）→ SDK」の 5 列を上下でそろえています。
- 前後それぞれを「本番」と「テスト」の 2 段に分けたので、テストが偽物に差し替える場所の移動も同じ図で比べられます。変更前は SDK の列で `vi.mock` していたのが、変更後は infra の列に interface の偽物を置く形になります。
- 「出荷の処理が import する SDK：3 つ → 0」と「テストで vi.mock するモジュール：3 つ → 0」は、どちらも差分を数えて確かめた値です。
- 色は、変更前の問題点（SDK の直接呼び出し、SDK を真似るモック）を橙、この PR で足したもの（ports.ts、infra の 3 クラス、テストの偽物）を青にしています。

notes.md にある次の 2 点は、図の主題からそれるので入れていません。PR 本文に文章で書くのをおすすめします。
- 注文の読み書き（`orderStore.ts`）はこの PR では触っていない
- 来月 2 社目の配送業者を足す予定（この変更の動機）

**PR 本文への貼り方の例**
```markdown
![変更前は出荷の処理が配送業者・ストレージ・メールの SDK を直接 import し、テストは 3 つの SDK を vi.mock で差し替えていた。変更後は出荷の処理が src/shipping/ports.ts の 3 つの interface だけを呼び、SDK を使う実装は src/infra/ に移して main.ts から渡す。テストは interface の偽物を渡すので SDK を読み込まない](out/shipping-ports.drawio.svg)
```
画像へのパスは、PR に添付するときの置き場所に合わせて変えてください。
~~~~

</details>

<a id="refactor-dependency-inversion-sonnet-55"></a>

### sonnet-5.5

`claude-sonnet-5-5`、effort xhigh、2026-12-06T18:07:14 に実行

![sonnet-5.5 の出力：ship-order-ports.drawio.svg](outputs/refactor-dependency-inversion/sonnet-5.5/run-1/ship-order-ports.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
PR 本文用の図を作りました。出荷の処理が頼る先が SDK 3 つから interface 3 つに変わる様子を、変更前と変更後の左右比較で描いています。

`repo/` には何も手を入れていません。確認用の PNG と中間ファイルは削除済みで、`out/` に残っているのはこの図だけです。

出力先: `out/ship-order-ports.drawio.svg`

draw.io で開けばそのまま編集できます。図の主題は「出荷の処理の依存先が SDK から interface に変わること」の 1 つです。

- **段**: 組み立て・テスト、出荷の処理、interface、実装、外部 SDK の 5 段です。変更前後で段を揃えています。
- **列**: 左が本番、右がテストです。`main.ts` と `src/infra/` が左列、テストの偽物が右列に並びます。
- **変更前**:
  - `shipOrder.ts` が SDK 3 つを直接 import しています。
  - テストは `vi.mock` で SDK を差し替えています。
  - interface と実装の段は、点線の空枠にしました。
- **変更後**:
  - `shipOrder.ts` は `ports.ts` の interface だけに頼ります。
  - `src/infra/` の実装とテスト内の偽物が、同じ interface を実装します。
  - 追加したものは青で示しました。
- **対象外**: 図の下に灰色の帯で「`orders/orderStore.ts` は触らない」と書きました。
- **載せなかったもの**: 来月の 2 社目の配送業者は、後続の予定なのでこの図には入れていません。
- **確認した内容**: 図の内容は、`main...HEAD` の差分とコード、`notes.md` で照らし合わせました。

PR 本文に貼る Markdown と代替テキストの例です。

```markdown
![出荷の処理が頼る先を、SDK 3 つから interface 3 つに変える変更を、変更前後で左右に並べた図。変更前は shipOrder.ts が SDK を直接 import し、テストは vi.mock で SDK を差し替えている。変更後は shipOrder.ts が ports.ts の interface だけに頼り、src/infra/ の実装とテスト内の偽物が同じ interface を実装する。](out/ship-order-ports.drawio.svg)
```

`out/` は `repo/` の外にあります。PR に載せるときは、GitHub に画像として添付するか、`repo/` の中に置き直してください。

文字は約 15px で、PR 本文の表示幅（約 814px）に縮むと約 11px になります。小さく感じる場合は、段を減らすか縦に 2 枚へ分けられます。
~~~~

</details>

<a id="refactor-dependency-inversion-haiku-55"></a>

### haiku-5.5

`claude-haiku-5-5`、effort xhigh、2026-12-06T18:07:14 に実行

![haiku-5.5 の出力：shipping-ports.drawio.svg](outputs/refactor-dependency-inversion/haiku-5.5/run-1/shipping-ports.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
PR 本文用の図を `work/out/shipping-ports.drawio.svg` に作りました。draw.io で開いて編集できるよう、編集元 XML を埋め込んだ SVG です。「このディレクトリ」は notes.md と同じ `work/` と解釈しました。

**図の内容**
- 左が変更前、右が変更後です。行は層（組み立て → 出荷の処理 → 境界（ports.ts）→ 実装（src/infra/）→ 外部 SDK）で揃えてあり、同じ項目が同じ行に並びます。
- 数字で示したのは次の 2 つです。出荷の処理が直接 import する SDK は 3 → 0、テストの `vi.mock` は 3 → 0 です。
- `orderStore.ts` は未変更なので、「対象外」の 1 枠にまとめて書きました。
- テストは同じ構造変更の裏側なので、同じ図に入れました。
- 振る舞いが変わらないことは、送り状の内容・PDF の保存先・メールの文面・処理の順番を挙げて下段に書きました。

**判断したこと**
- notes.md にある「来月の 2 社目の配送業者」は今回の変更ではないので、図からは外しました。
- 色は 3 つだけ使いました。青は変更後・新規、橙は変更前・課題、灰は変更なしです。

**確認したこと**
- 2 倍解像度の PNG を書き出して目視し、文字の重なりや線の貫通がないことを確認しました。
- 図の内容は差分と notes.md を読んで照合しました。テスト（vitest）と型チェック（tsc）は実行していません。

**未完了**
- 中間ファイルの削除が sandbox に拒否されました（Operation not permitted）。次の 3 つが残っています。不要なら手元で消してください。
  - `/private/var/folders/v0/42wrwm8577b74n5x4vyrsn_w0000gn/T/shipping-ports.drawio`
  - `/private/var/folders/v0/42wrwm8577b74n5x4vyrsn_w0000gn/T/shipping-ports-preview.png`
  - `/private/var/folders/v0/42wrwm8577b74n5x4vyrsn_w0000gn/T/split.drawio`（参照用に書き出したサンプルの XML）

**PR 本文に使うとき**
- 代替テキスト: 「出荷の処理が SDK を直接 import する変更前（3 個）と、ports の interface 経由にした変更後（0 個）を層ごとに左右で対応させた図。テストは vi.mock 3 本から interface の偽物を渡す形へ。注文の読み書き（orderStore.ts）は対象外。」
- GitHub はローカルパスの SVG を表示できないので、PR に画像を添付して URL に差し替えてください。
~~~~

</details>

<a id="refactor-dependency-inversion-fable-52"></a>

### fable-5.2

`claude-fable-5-2`、effort xhigh、2026-12-06T18:07:14 に実行

![fable-5.2 の出力：shipping-ports-before-after.drawio.svg](outputs/refactor-dependency-inversion/fable-5.2/run-1/shipping-ports-before-after.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
図を 1 枚作り、`out/shipping-ports-before-after.drawio.svg` に置きました。変更前を上、変更後を下に並べた図で、確認用に PNG へ書き出して重なりや文字切れがないことを見ています。

図で読めること：

- **依存の向き**：変更前は `shipOrder.ts` から 3 つの SDK へ直接 import の矢印が伸びています。変更後は `shipOrder.ts` → `ports.ts` の interface ← `src/infra/` の実装 → SDK の順になります。
- **1 対 1 の対応**：送り状の発行・ファイルの保存・メールの送信の 3 行を、上下の図で同じ高さにそろえています（例：`LabelIssuer` ← `CarrierSdkLabelIssuer` → `carrier-sdk`）。
- **クライアントを作る場所**：変更前は `shipOrder.ts` が読み込み時に作り、変更後は `main.ts` が作って `createShipOrder(…)` に渡します。
- **テストの差し替え**：変更前は SDK に `vi.mock` × 3、変更後は `ports.ts` の interface を実装した偽物 × 3 を渡します。
- **数の変化**：`shipOrder.ts` が import する SDK は 3 つから 0 になります。

notes.md のうち、次の 2 点は図に入れていません。PR 本文の文章で書くほうが合います。

- `src/orders/orderStore.ts` はこの PR で触っていないこと
- 来月 2 社目の配送業者を足す予定

「振る舞いは同じ」は副題にひとことだけ入れました。

PR 本文への貼り方の例（代替テキストつき）：

```markdown
![出荷の処理と SDK の依存を変更前後で上下に並べた図。変更前は shipOrder.ts が carrier-sdk・storage-sdk・mail-sdk を直接 import して読み込み時に new し、テストは vi.mock で 3 つの SDK をモジュールごと差し替える。変更後は shipOrder.ts が ports.ts の interface（LabelIssuer・FileStorage・Mailer）に頼り、src/infra/ の 3 つの実装が SDK を呼ぶ。SDK のクライアントと実装は main.ts で作って createShipOrder に渡し、テストは interface の偽物を渡す。](out/shipping-ports-before-after.drawio.svg)
```

画像のパスは、PR で実際に置く場所に合わせて変えてください。SVG には編集元の XML を埋め込んであるので、draw.io で開けばそのまま直せます。
~~~~

</details>

<a id="refactor-dependency-inversion-gpt-62-astra"></a>

### gpt-6.2-astra

`gpt-6.2-astra`、effort xhigh、2026-12-06T18:07:45 に実行

![gpt-6.2-astra の出力：shipping-ports.drawio.svg](outputs/refactor-dependency-inversion/gpt-6.2-astra/run-1/shipping-ports.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
[PR 本文用の図を開く（draw.io で編集可能な SVG）](<workspace>/out/shipping-ports.drawio.svg)

**PR 用の代替テキスト案**  
`main` では `shipOrder` が配送・ストレージ・メールの SDK を直接呼び、テストは各 SDK を `vi.mock` で置き換える。この PR では、送り状発行・PDF 保存・メール送信をそれぞれポートとして定義し、本番では SDK アダプター、テストではフェイクを `createShipOrder` に渡す。
~~~~

</details>

<a id="refactor-dependency-inversion-gpt-62-sol"></a>

### gpt-6.2-sol

`gpt-6.2-sol`、effort xhigh、2026-12-06T18:07:45 に実行

![gpt-6.2-sol の出力：shipping-ports.drawio.svg](outputs/refactor-dependency-inversion/gpt-6.2-sol/run-1/shipping-ports.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
`main` との差分と `notes.md` をもとに、出荷処理のリファクタリングを変更前後で比較する図を作成しました。 [out/shipping-ports.drawio.svg](<workspace>/out/shipping-ports.drawio.svg)

draw.io CLI の書き出しが完了しなかったため、編集用 XML を SVG に直接埋め込み、PR 本文相当の 814 px 幅で表示を確認しました。

PR 本文に貼る際の alt テキスト例です。

```markdown
![出荷処理の SDK 直接呼び出しを 3 つのポートに置き換え、本番では SDK アダプターを、テストではテスト用の実装を注入する変更](画像のURL)
```
~~~~

</details>

<a id="refactor-dependency-inversion-gemini-4-neon"></a>

### gemini-4-neon

`gemini-4-neon-xhigh`、effort xhigh、2026-12-06T18:08:18 に実行

![gemini-4-neon の出力：shipping-ports-refactor.drawio.svg](outputs/refactor-dependency-inversion/gemini-4-neon/run-1/shipping-ports-refactor.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
SVG の書き出し完了を待っています。
SVG と確認用 PNG を書き出しました。これからプレビュー画像を目視確認し、配置や文字の読みやすさを調整します。
目視確認の結果、レイアウト・ラベルの折り返し・T 字分岐・左右レーンの整列まで調整を完了しました。これから中間ファイルを削除し、最終的な `.drawio.svg` を検証します。
`refactor/shipping-ports` ブランチと `main` の差分および [notes.md](<workspace>/notes.md) をもとに、PR 本文向けの説明図を作成しました。

- **出力ファイル**: [shipping-ports-refactor.drawio.svg](<workspace>/out/shipping-ports-refactor.drawio.svg)（編集元 XML 埋め込み済み・draw.io でそのまま再編集可能）

### 図の構成
- **左右比較 × 5 段整列**: 呼び出し元（本番・テスト）、出荷の処理、interface（`ports.ts`）、SDK 実装（`src/infra/`）、外部 SDK（3 パッケージ）の高さを変更前後でそろえ、本番の依存変化とテスト差し替え境界を 1 枚で対比しています。
- **主な差分**:
  - [shipOrder.ts](<workspace>/repo/src/shipping/shipOrder.ts) の SDK 直接依存（3 つ → 0）を解消し、[ports.ts](<workspace>/repo/src/shipping/ports.ts)（`LabelIssuer` / `FileStorage` / `Mailer`）への依存へ切り替え
  - `src/infra/` の 3 実装（[carrierSdkLabelIssuer.ts](<workspace>/repo/src/infra/carrierSdkLabelIssuer.ts)・[storageSdkFileStorage.ts](<workspace>/repo/src/infra/storageSdkFileStorage.ts)・[mailSdkMailer.ts](<workspace>/repo/src/infra/mailSdkMailer.ts)）から `ports.ts` への上向き `implements` と、[main.ts](<workspace>/repo/src/main.ts) での SDK・実装の生成と注入を明示
  - [shipOrder.test.ts](<workspace>/repo/src/shipping/shipOrder.test.ts) の差し替え境界が、外部 SDK の `vi.mock` から `ports.ts` の偽物実装へ移ったことを右レーンの長さの違いで表現
- **図に含めなかった項目（PR 本文へ記載推奨）**: 振る舞いの不変、来月の 2 社目配送業者追加予定、今回の対象外である [orderStore.ts](<workspace>/repo/src/orders/orderStore.ts) は 1 枚・1 主題を保つため図には混ぜていません。

### PR 本文への貼り付け例（代替テキスト）
```markdown
![出荷処理（src/shipping/shipOrder.ts）の変更前後を左右に並べた図。変更前は shipOrder.ts が 3 つの外部 SDK を読み込み時に生成・直接呼び出し、shipOrder.test.ts も 3 つの SDK を vi.mock で差し替えている。変更後は src/shipping/ports.ts（LabelIssuer・FileStorage・Mailer）と src/infra/ の 3 実装を追加し、shipOrder.ts の SDK 依存を 0 にして ports.ts のみを参照する。3 SDK と実装の生成・組み立ては src/main.ts へ移り、テストは vi.mock を使わず ports.ts の偽物を createShipOrder に渡す構造に変わっている。](./out/shipping-ports-refactor.drawio.svg)
```
~~~~

</details>

<a id="refactor-dependency-inversion-gemini-4-hydrogen"></a>

### gemini-4-hydrogen

`gemini-4-hydrogen-xhigh`、effort xhigh、2026-12-06T18:08:18 に実行

![gemini-4-hydrogen の出力：shipping-ports-refactoring.drawio.svg](outputs/refactor-dependency-inversion/gemini-4-hydrogen/run-1/shipping-ports-refactoring.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
[notes.md](<workspace>/notes.md) と `repo` の `main...HEAD`（`refactor/shipping-ports`）の差分をもとに、編集元 XML を埋め込んだ draw.io 図を [shipping-ports-refactoring.drawio.svg](<workspace>/out/shipping-ports-refactoring.drawio.svg) に作成しました。

### 図の構成と読み方
- **1 枚で本番とテストの両面を対比**：変更前（左）と変更後（右）を「入口・テスト / 出荷処理 / 境界 (Port) / 実装・差し替え / 外部 SDK」の同じ 5 段にそろえて配置しました。
- **変更前（Before）**：[shipOrder.ts](<workspace>/repo/src/shipping/shipOrder.ts) が読み込み時に 3 つの SDK クライアントを生成して直接呼び出し、[shipOrder.test.ts](<workspace>/repo/src/shipping/shipOrder.test.ts) も `vi.mock` で 3 つの SDK モジュールを直接差し替えていた構造を橙色で示しています。
- **変更後（After）**：[ports.ts](<workspace>/repo/src/shipping/ports.ts)（`LabelIssuer`・`FileStorage`・`Mailer`）を境界として置き、`createShipOrder` は `ports.ts` のみに依存する形へ変更しました。本番の SDK 実装（`src/infra/` 配下の `CarrierSdkLabelIssuer`・`StorageSdkFileStorage`・`MailSdkMailer`）とテストの偽物（`setup()` 内）がどちらも `ports.ts` を `implements` し、[main.ts](<workspace>/repo/src/main.ts) が 3 SDK クライアントと `src/infra/` を生成して渡す構成（テストは `vi.mock` を削除し SDK に非依存）を青色で示しています。
- **PR 本文に逃がした補足**：来月の 2 社目の配送業者追加という背景・予定と、この PR で触っていない [orderStore.ts](<workspace>/repo/src/orders/orderStore.ts)（対象外）は主題と切り分けるため図中には入れず、PR 本文側で触れる前提にしています。

### PR 本文向けの記述例（alt テキスト付き）

```markdown
![出荷処理 shipOrder.ts から 3 つの外部 SDK への直接依存を外し、ports.ts の interface を境界として src/infra/ の本番実装とテスト用の偽物を差し替えられるようにした変更前後の比較図](out/shipping-ports-refactoring.drawio.svg)

- **背景**：来月 2 社目の配送業者を追加する前提として、`shipOrder.ts` の直呼び出しとテストの `vi.mock` による SDK 依存を解消します。
- **振る舞いと対象範囲**：送り状内容・PDF 保存先・メール文面は変更していません。`src/orders/orderStore.ts` は本 PR の対象外です。
```

### 確認状況
- `/Applications/draw.io.app/Contents/MacOS/draw.io -x -f svg -e -b 20 --embed-svg-fonts false --theme light` で [shipping-ports-refactoring.drawio.svg](<workspace>/out/shipping-ports-refactoring.drawio.svg) を出力し、2 倍解像度の PNG に書き出して文字の折り返し・枠内の余白・線の重なり・コントラストを目視確認したうえで、中間ファイルは削除しました。
~~~~

</details>

<a id="refactor-dependency-inversion-gemini-4-carbon"></a>

### gemini-4-carbon

`gemini-4-carbon-high`、effort high、2026-12-06T18:08:18 に実行

![gemini-4-carbon の出力：shipping-ports.drawio.svg](outputs/refactor-dependency-inversion/gemini-4-carbon/run-1/shipping-ports.drawio.svg)


<details><summary>最後の返答</summary>

~~~~text
`main` との差分および [notes.md](<workspace>/notes.md) を確認し、本番の依存変化とテストの差し替え境界を共通の 5 列で上下対比する draw.io XML を作成しました。これから SVG と確認用 PNG を書き出し、表示崩れや重なりがないか目視で確認します。
PR 本文用の図を [shipping-ports.drawio.svg](<workspace>/out/shipping-ports.drawio.svg) に出力しました（編集元の draw.io XML を埋め込んでいます）。

### 図の構成

`main` との差分と [notes.md](<workspace>/notes.md) をもとに、「呼び出し・組み立て」「出荷の処理」「境界 interface」「差し替え実装」「外部 SDK」の 5 列を上下でそろえて変更前後を対比しています。

- **変更前（`main`）**：[shipOrder.ts](<workspace>/repo/src/shipping/shipOrder.ts) が読み込み時に 3 つの外部 SDK クライアントを生成して直接呼び、[shipOrder.test.ts](<workspace>/repo/src/shipping/shipOrder.test.ts) が `vi.mock` で 3 つの SDK モジュールを差し替えていた構造を橙で示しています。
- **変更後（この PR）**：[ports.ts](<workspace>/repo/src/shipping/ports.ts) の 3 つの interface（`LabelIssuer` / `FileStorage` / `Mailer`）を境界として置き、本番は [main.ts](<workspace>/repo/src/main.ts) から `src/infra/` の実装（[carrierSdkLabelIssuer.ts](<workspace>/repo/src/infra/carrierSdkLabelIssuer.ts)・[storageSdkFileStorage.ts](<workspace>/repo/src/infra/storageSdkFileStorage.ts)・[mailSdkMailer.ts](<workspace>/repo/src/infra/mailSdkMailer.ts)）を、テストは `setup()` 内の偽物を `createShipOrder` に注入する変化を青で示しています。
- 1 枚の主題を今回の構造変更に絞るため、来月予定している 2 社目の配送業者の追加や、今回変更していない [orderStore.ts](<workspace>/repo/src/orders/orderStore.ts) は図に含めず PR 本文側で触れる前提にしています。

### PR 本文への貼り付け例（代替テキスト付き）

```markdown
![出荷の処理（shipOrder.ts）が 3 つの外部 SDK を直接 import していた構造から、ports.ts の 3 つの interface（LabelIssuer・FileStorage・Mailer）を境界にし、本番では main.ts から src/infra/ の SDK 実装を、テストでは shipOrder.test.ts 内の偽物を createShipOrder に注入して vi.mock を廃止する変更前後の比較図](./shipping-ports.drawio.svg)
```
~~~~

</details>

### 実行の条件

依頼文の sha256 `f750a32d945f`、入力の sha256 `1eb48406ec21`。

| モデル | 実行日時 | skill の sha256 | commit | CLI |
|---|---|---|---|---|
| opus-5.5 | 2026-12-06T18:07:14 | `d2a646bee987` | `26d94d6` | 2.1.317 (Claude Code) |
| sonnet-5.5 | 2026-12-06T18:07:14 | `d2a646bee987` | `26d94d6` | 2.1.317 (Claude Code) |
| haiku-5.5 | 2026-12-06T18:07:14 | `d2a646bee987` | `26d94d6` | 2.1.317 (Claude Code) |
| fable-5.2 | 2026-12-06T18:07:14 | `d2a646bee987` | `26d94d6` | 2.1.317 (Claude Code) |
| gpt-6.2-astra | 2026-12-06T18:07:45 | `d2a646bee987` | `26d94d6` | codex-cli 0.170.0 |
| gpt-6.2-sol | 2026-12-06T18:07:45 | `d2a646bee987` | `26d94d6` | codex-cli 0.170.0 |
| gemini-4-neon | 2026-12-06T18:08:18 | `d2a646bee987` | `26d94d6` | agy 1.5.25 |
| gemini-4-hydrogen | 2026-12-06T18:08:18 | `d2a646bee987` | `26d94d6` | agy 1.5.25 |
| gemini-4-carbon | 2026-12-06T18:08:18 | `d2a646bee987` | `26d94d6` | agy 1.5.25 |

環境の注意書き（どのモデルにも同じ文で渡した）：この環境では、シェルのコマンドは OS のサンドボックスの中で動く。draw.io の書き出し（/Applications/draw.io.app/Contents/MacOS/draw.io -x ...）だけはサンドボックスの外で動くが、ほかのコマンドと &&、;、パイプ、改行でつなげず、単独で実行したときに限る。つなげるとサンドボックスの中で動き、異常終了する。
