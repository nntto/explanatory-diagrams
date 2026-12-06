[English](README.md) | [简体中文](README.zh-CN.md) | 日本語

# explanatory-diagrams

差分テキストや設計メモ、スクリーンショットを渡すだけで、draw.io 形式の説明図を生成するスキルです。出力した画像には編集データが埋め込まれているため、あとからいつでも修正できます。

## なぜ draw.io なのか

表現の自由度、文字と構造の正確さ、あとからの修正しやすさを両立するための選択です。

![Mermaid・画像生成・draw.io の比較表](docs/why-drawio.ja.drawio.svg)

Mermaid などのテキスト記法は手軽な一方、決まった種類の図を自動配置するため構図に制約があります。画像生成 AI は見た目を整えやすいものの、細かい文字や線が指示からずれやすく、部分的な修正も困難です。draw.io なら図形・アイコン・画面キャプチャを意図どおりに配置でき、特定の箇所だけを手直しできます。その代わり、差分は XML になるためテキストとしては読みにくく、draw.io デスクトップ版が必要です。

## 作図例

表現の引き出しとして 37 枚のサンプルを用意しています。サンプルはそのまま当てはめる型ではなく、説明する内容に合わせて図を組み立てる際の参考として取り入れます。

- **[サンプル一覧（全 37 枚）](skills/explanatory-diagrams/samples/README.md)**：インフラ構成図、シーケンス図、状態遷移図・状態×イベント表、境界値マップ、競合トレース、多層防衛線、層別 PR 範囲図、UI 変更の比較図など

### インフラ構成図

2 つのアベイラビリティゾーン（AZ）にまたがる注文 API の冗長構成です。リクエストの流れに番号を振って順に追えるようにし、RDS からスタンバイへの同期複製も表しています。

![注文 API を 2 つの AZ に分散配置した AWS 構成図。ALB がリクエストを振り分け、RDS はスタンバイへ同期複製を行う](skills/explanatory-diagrams/samples/aws-architecture/aws-architecture.drawio.svg)

### UI の変更比較

テーマカラー変更前後の画面比較です。変更箇所を枠線で囲み、枠番号と下部の対比表を対応づけることで、どのスタイル値がどう変わったかを一目で確認できます。

![日付範囲の塗り、フォーカスリング、リンクボタンの変更箇所を変更前後で対比した UI 比較図](skills/explanatory-diagrams/samples/design-before-after/design-before-after.drawio.svg)

### 機能追加に必要な変更箇所の比較

リファクタリングの前後で、機能を 1 つ追加するときに編集するファイルと行をコード断片で左右に並べた図です。追加する行を帯で強調して作業順に番号を振り、対象ファイル数と追加行数を下の表にまとめているため、コード全体を読まなくても次の改修の手間がどれだけ減るかが分かります。

![商品の一覧に「複製」の Server Action を足すときに書く行を、ProductPage をなくす変更の前後で、コードの断片で並べた図](skills/explanatory-diagrams/samples/before-after-edit-points/before-after-edit-points.drawio.svg)

※ リポジトリ内の全 37 サンプル図は、このスキルと Gemini 4 Neon（high）で生成したものを手本として整え、英語・簡体字中国語へ展開したものです。最新 9 モデル（Opus 5.5・GPT-6.2・Gemini 4 等）の同一お題による比較出力は [モデル別の検証結果](tests/skill-evals/explanatory-diagrams/README.md)（改訂ごとの推移は [ベンチマーク変更履歴](tests/skill-evals/explanatory-diagrams/CHANGELOG.md)）を参照してください。

## 必要な環境

以下のツールを使用します。

- **draw.io（デスクトップ版）**：図の書き出しに使用（macOS の標準アプリケーションパスを想定）。
- **Python 3**：スクリーンショットを図に埋め込む前処理に使用。

サンドボックス環境で動かす場合は、[サンドボックスの設定手順](docs/sandbox.ja.md) を確認してください。

## インストール

利用環境に合わせて、以下のいずれかの方法で導入します。

### 1. skills CLI（推奨）

```sh
npx skills@latest add nntto/explanatory-diagrams --skill explanatory-diagrams -g -a claude-code -a codex
```

現在のプロジェクトにのみ適用する場合は `-g` を外します。

### 2. Claude Code プラグイン

```sh
claude plugin marketplace add nntto/explanatory-diagrams
claude plugin install explanatory-diagrams@nntto
```

※ Claude Code 2.1.142 以降が必要です。

### 3. 手動配置

リポジトリをクローンし、スキルの配置先へシンボリックリンクを作成します。

```sh
git clone https://github.com/nntto/explanatory-diagrams.git
mkdir -p ~/.claude/skills ~/.agents/skills
ln -s "$PWD/explanatory-diagrams/skills/explanatory-diagrams" ~/.claude/skills/explanatory-diagrams
ln -s "$PWD/explanatory-diagrams/skills/explanatory-diagrams" ~/.agents/skills/explanatory-diagrams
```

## 使い方

作図のもとになる資料（差分、メモ、画像）を指定し、普段の言葉で指示を出します。

- 「この PR の変更内容を説明する図を作って。main ブランチとの差分を見て。」
- 「infra.diff をもとに、インフラ構成の変更図を描いて。」
- 「変更前後のスクリーンショットをもとに、UI カラーの変更箇所を比べる図を作って。」

明示的にスキルを指定して呼び出す構文も利用できます。

- Claude Code：`/explanatory-diagrams`（プラグイン導入時は `/explanatory-diagrams:explanatory-diagrams`）
- Codex：`$explanatory-diagrams`

図中のテキストは、図を載せる文書の言語に合わせて出力されます。

## モデル別の出力結果

複数モデルに同一の指示と資料を渡したときの出力を、[評価ディレクトリ](tests/skill-evals/explanatory-diagrams/README.md) にまとめています。

## ライセンス

[MIT License](LICENSE) のもとで公開しています。ただし、サンプルおよび評価結果に含まれる AWS アイコンは本ライセンスの対象外であり、[AWS アイコンの利用規約](https://aws.amazon.com/architecture/icons/) に従います。
