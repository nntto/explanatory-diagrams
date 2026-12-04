English | [简体中文](sandbox.zh-CN.md) | [日本語](sandbox.ja.md)

# Sandbox Configuration

draw.io crashes when exporting inside an OS sandbox. If your agent runs in a sandboxed environment, allow only the draw.io export command to run outside the sandbox. The paths below assume macOS.

## Claude Code

Add the draw.io binary to `sandbox.excludedCommands` in your settings:

```json
{
  "sandbox": {
    "excludedCommands": ["/Applications/draw.io.app/Contents/MacOS/draw.io:*"]
  }
}
```

## Codex

Add the following rule to a `.rules` file under `~/.codex/rules/` (for example, `~/.codex/rules/drawio.rules`):

```python
prefix_rule(pattern=["/Applications/draw.io.app/Contents/MacOS/draw.io", "-x"], decision="allow")
```

## Important Caveat

Both exceptions apply only when the draw.io command is invoked by itself. Chaining it with other commands via `&&`, `;`, or pipes forces it back into the sandbox and causes the export to fail.
