[English](sandbox.md) | [简体中文](sandbox.zh-CN.md) | 日本語

# サンドボックス環境での設定

draw.io の書き出しは OS のサンドボックス内では異常終了します。エージェントをサンドボックス上で動かす場合は、draw.io のコマンドだけをサンドボックス外で実行するよう設定してください。以下のパスは macOS の draw.io を想定しています。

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

## 設定が適用される条件

どちらの設定も、draw.io のコマンドを単独で実行した場合にのみ有効です。`&&`・`;`・パイプなどで他のコマンドとつなぐとサンドボックス内で実行され、書き出しが失敗します。
