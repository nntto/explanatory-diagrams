[English](sandbox.md) | 简体中文 | [日本語](sandbox.ja.md)

# 沙箱环境配置

draw.io 在操作系统沙箱内执行导出时会异常崩溃。如果 agent 运行在沙箱环境中，请将 draw.io 的导出命令排除在沙箱之外。以下路径以 macOS 下的 draw.io 为例。

## Claude Code

在配置文件的 `sandbox.excludedCommands` 中添加 draw.io 命令：

```json
{
  "sandbox": {
    "excludedCommands": ["/Applications/draw.io.app/Contents/MacOS/draw.io:*"]
  }
}
```

## Codex

在 `~/.codex/rules/` 目录下的 `.rules` 文件（例如 `~/.codex/rules/drawio.rules`）中添加以下规则：

```python
prefix_rule(pattern=["/Applications/draw.io.app/Contents/MacOS/draw.io", "-x"], decision="allow")
```

## 生效条件

上述配置仅在单独执行 draw.io 命令时生效。若通过 `&&`、`;` 或管道与其他命令串联，仍会落回沙箱内执行并导致导出失败。
