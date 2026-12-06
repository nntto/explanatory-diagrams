[English](sandbox.md) | [简体中文](sandbox.zh-CN.md) | 日本語

# サンドボックス環境での設定

draw.io の書き出しは OS のサンドボックス内では異常終了します。エージェントをサンドボックス上で動かす場合は、draw.io のコマンドだけをサンドボックス外で実行するよう設定してください。

## OS ごとの draw.io 実行パス

以下の設定例は macOS のパスで記載しています。Linux や Windows では利用環境の実行ファイルパスに読み替えてください。

| OS | 代表的な実行パス |
|---|---|
| macOS | `/Applications/draw.io.app/Contents/MacOS/draw.io` |
| Linux | `/usr/bin/drawio` または `/snap/bin/drawio` |
| Windows | `C:\Program Files\draw.io\draw.io.exe` |

## Claude Code

設定ファイルの `sandbox.excludedCommands` に draw.io のコマンドを追加します。

```json
{
  "sandbox": {
    "excludedCommands": ["/Applications/draw.io.app/Contents/MacOS/draw.io:*"]
  }
}
```

## Codex

`~/.codex/rules/` 配下の `.rules` ファイル（例：`~/.codex/rules/drawio.rules`）に次のルールを追加します。

```python
prefix_rule(pattern=["/Applications/draw.io.app/Contents/MacOS/draw.io", "-x"], decision="allow")
```

## Antigravity

Antigravity の通常セッションでは、エージェントが `draw.io -x` をサンドボックス外で単独実行するときに許可確認が表示されます。「常に許可（Always allow）」を選ぶと、先頭コマンド（`draw.io -x`）の前方一致で以降の書き出しも自動承認されます。

## 設定が適用される条件

いずれのエージェントでも、draw.io のコマンドを単独で実行した場合にのみ有効です。`&&`・`;`・パイプ・改行などで他のコマンドとつなぐとサンドボックス内で実行されたり、前方一致の自動承認が効かなくなったりして書き出しが失敗します。
