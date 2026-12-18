# スキルの評価（eval）

スキルに同じ依頼を渡し、モデルごとの出力を並べて比較する仕組みである。依頼文・入力ファイル・スキル本体・システム指示を固定し、モデルと effort だけを変えて実行する。

現在は `explanatory-diagrams`（図解スキル）のケースを収録している。スキル本体は [skills/explanatory-diagrams/](../../skills/explanatory-diagrams/) にあり、`explanatory-diagrams/suite.json` の `skill` がそのパスを参照する。モデルごとの出力は [explanatory-diagrams/README.md](explanatory-diagrams/README.md) にまとめている。

## 固定する条件

| 対象 | 配置場所・方法 |
|---|---|
| 依頼文 | `cases/<case>/prompt.md` の本文。普段どおりの短い指示とし、出力先ディレクトリだけを指定する |
| 前提資料 | `cases/<case>/input/`。説明対象のメモや添付画像。`setup.sh` が作業ディレクトリへ配置する |
| スキル本体 | 実行開始時に `results/<日時>/_skill/` へコピーし、全実行で同じスナップショットを使う。commit と sha256 を記録する |
| 読み込む指示 | このスキルと環境上の注意書き（後述）のみ。ユーザー側の `CLAUDE.md`・`AGENTS.md`・メモリ・他スキル・MCP は読み込まない |
| 実行環境 | OS のサンドボックス内で実行し、draw.io の書き出しコマンドだけをサンドボックス外で動かす |

モデルの出力にはばらつきがあるため、同じ入力でも毎回まったく同じ図にはならない。再現性やばらつきを見る場合は `--runs 2` 以上を指定する。

### 隔離の仕組み

- **Claude**：`CLAUDE_CODE_DISABLE_CLAUDE_MDS`・`CLAUDE_CODE_DISABLE_AUTO_MEMORY`・`CLAUDE_CODE_DISABLE_BUNDLED_SKILLS` を `1` に設定し、`--setting-sources project` でユーザー設定と他スキルを除外する。スキルはプラグイン形式にまとめて `--plugin-dir` で渡す。Bash はサンドボックス内で動かし、`excludedCommands` で draw.io のみ除外する。書き込み先は Codex にそろえ、作業ディレクトリ・`$TMPDIR`・`/tmp` に限る。
- **Codex**：実行ごとに一時的な `HOME` と `CODEX_HOME` を作成する。`auth.json` はコピーせずシンボリックリンクのみを張り、終了後に一時ディレクトリごと削除する。`skills.bundled.enabled=false` と `--disable apps --disable plugins` で他スキルを除外し、ツール構成を Claude（シェル・ファイル編集・画像閲覧）にそろえるため `web_search="disabled"` と `--disable image_generation` を指定する。`--sandbox workspace-write` で実行し、`rules/drawio.rules` で `draw.io -x` のみサンドボックス外での実行を許可する。
- **Antigravity（`agy`）**：作業ディレクトリ配下の `.agents/skills/` へスキルのスナップショットを最優先配置し、`GEMINI.md` に環境上の注意書きと Web 検索・ブラウザ・画像生成を使わない制約を記載する。`--disable-slash-commands`・`--dangerously-skip-permissions`・`enableTerminalSandbox=false` で非対話実行する。
- **環境上の注意書き**：draw.io がサンドボックス外で動くのは、他のコマンドと連結せず単独で実行した場合に限る（連結するとサンドボックス内で異常終了する）。評価環境特有の制約であるため、同じ文面を Claude には `--append-system-prompt`、Codex には一時的な `CODEX_HOME/AGENTS.md` として渡す。文面は `run_skill_eval.py` の `ENV_NOTE` に定義し、結果ページにも記載する。

## 使い方

リポジトリのルートディレクトリで実行する。

```bash
python3 tests/skill-evals/run_skill_eval.py run explanatory-diagrams
```

- `--model gpt-6.3-astra gpt-6.2-astra` のように、`suite.json` の `models[].id` で対象モデルを絞れる。
- `--case 'design-*'` で対象ケースを絞れる。
- `--jobs` は並列実行数（既定 3）。Claude 系モデルは共通の利用上限を消費する点に注意する。
- 実行結果は `explanatory-diagrams/results/<日時>/` に出力される。同ディレクトリの `README.md` に、依頼文・入力・関連サンプル・各モデルの出力図・所要時間・費用目安・スキル参照の有無が公開ページと同じ形式でまとまる。
- 結果ページのみ再生成する場合は `run_skill_eval.py report <結果ディレクトリ>` を実行する。

`results/` は Git にコミットしない。公開したい結果だけ `publish` で `explanatory-diagrams/outputs/` へコピーし、[explanatory-diagrams/README.md](explanatory-diagrams/README.md) を再生成してからコミットする。コピー対象は各モデルが `out/` に出力したファイルと実行記録（`runs.json`）のみで、サイズが大きい `transcript.jsonl` は含めない。歴代の代表出力を改訂間で比較するためのスナップショットは `explanatory-diagrams/history/` に独立保存し、[explanatory-diagrams/CHANGELOG.md](explanatory-diagrams/CHANGELOG.md) から参照する（`publish` では上書きされない）。

```bash
python3 tests/skill-evals/run_skill_eval.py publish tests/skill-evals/explanatory-diagrams/results/<日時>
```

- 公開済みの他モデルの結果は保持され、同一モデルの結果だけが上書きされる。異なるベンダーを別々に実行しても 1 つの README に統合される。
- 依頼文・入力・スキル本体のいずれかが公開済みデータと一致しない場合は、異なる条件の結果を混ぜないようエラーで停止する。
- 依頼文・入力・スキル本体を変更した場合は全モデルを再実行し、初回の `publish` 前に一度だけ `outputs/<case>/` を削除する。同一条件での実行結果であれば、複数回に分けて `publish` してもそのまま統合される。
- 最終応答に含まれる一時ディレクトリの絶対パスは、`<workspace>` へ置換して保存する。
- 出力ファイルをスキル配下に置かないのは、スキル配布物への混入と、次回評価時にモデルが過去出力をサンプルと混同して流用する事態を防ぐためである。

Claude Code 組み込みの `claude plugin eval` でも同じケースを実行できる（Claude 系モデルのみ）。各ケースはその形式（`prompt.md`・`case.yaml`・`graders/`）に準拠しており、合格条件は Skill ツールの使用（`graders/skill-used.md`）と `out/` 配下への `.drawio.svg` 出力（`graders/diagram-svg.md`）である。

```bash
python3 tests/skill-evals/run_skill_eval.py official explanatory-diagrams --model sonnet-5.5
```

## ケースを追加する

1. `explanatory-diagrams/cases/<case>/` を作成し、`prompt.md`（frontmatter と依頼文）・`case.yaml`・`setup.sh`・`input/`・`graders/` を配置する（既存ケースを複製すると早い）。
2. 関連サンプルがある場合は、`suite.json` の `cases.<case>.references` にスキル内のパス（`samples/<name>/<name>.drawio.svg`）を指定する。結果ページと公開ページに関連サンプルとして表示される。
3. `setup.sh` が `input/` の単純コピー以外の準備を行う場合は、作業ディレクトリに何を配置するかを `suite.json` の `cases.<case>.workspace` に記載する（README の入力欄へ反映される）。たとえば `refactor-dependency-inversion` では、`input/before` と `input/after` から Git リポジトリを組み立てて `main` との差分を読ませている。
4. 入力データに実在の企業・人物・業務資料は使わず、架空の題材を用意する。画面キャプチャが必要なら `sources/mock-admin-ui/` のような架空画面から撮影する。

## 画面キャプチャの生成方法

`explanatory-diagrams/sources/mock-admin-ui/` は、AntD で構築した架空の雑貨店管理画面である。ケース `design-token-change` の入力画像およびスキルのサンプル `design-before-after` はここから撮影した。店舗名・人名・住所・電話番号・注文データはいずれも架空であり、`cases/*/input/` のデータや業務ルールもすべて架空である。

```bash
cd tests/skill-evals/explanatory-diagrams/sources/mock-admin-ui
npm install
node shoot.js shots
```

## 前提条件

- 公開している結果は macOS と draw.io デスクトップ版（`/Applications/draw.io.app`）で実行したものであり、他 OS では未検証。
- `official`（`claude plugin eval`）はスキルをこのリポジトリへ移行した後は未実行。
- 対象モデルの CLI と draw.io デスクトップ版がインストール済みであること。
- Codex CLI は `gpt-6.3-astra` の評価に `0.177.1`、`gpt-6.2` 系の評価に `0.170.0` を使用した。今回の ChatGPT アカウントでは `0.170.0` で `gpt-6.3-astra` を指定すると、生成前に未対応のエラーが返った。各回のバージョンは [実行結果](explanatory-diagrams/README.md) の「実行の条件」表で確認できる。
- 検証環境の Mac では、`~/.docker` 配下にシンボリックリンクがあると Bash 許可付きの `claude plugin eval` が実行前に停止する事象を確認している。
