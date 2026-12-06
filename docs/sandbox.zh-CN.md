[English](sandbox.md) | 简体中文 | [日本語](sandbox.ja.md)

# 沙箱环境配置

draw.io 在操作系统沙箱内执行导出时会异常崩溃。如果 agent 运行在沙箱环境中，请将 draw.io 的导出命令排除在沙箱之外。

## 各操作系统的 draw.io 可执行文件路径

以下示例使用 macOS 路径。在 Linux 或 Windows 环境中，请替换为对应的可执行文件路径。

| 操作系统 | 常见路径 |
|---|---|
| macOS | `/Applications/draw.io.app/Contents/MacOS/draw.io` |
| Linux | `/usr/bin/drawio` 或 `/snap/bin/drawio` |
| Windows | `C:\Program Files\draw.io\draw.io.exe` |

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

## Antigravity

在 Antigravity 交互式会话中，agent 在沙箱外单独执行 `draw.io -x` 时会弹出权限确认。选择“始终允许（Always allow）”后，后续相同前缀（`draw.io -x`）的导出命令也会自动放行。

## 生效条件

以上配置均仅在单独执行 draw.io 命令时生效。若通过 `&&`、`;`、管道或换行与其他命令串联，仍会落回沙箱内执行（或使前缀自动放行失效）并导致导出失败。
