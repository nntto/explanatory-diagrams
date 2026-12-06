English | [简体中文](sandbox.zh-CN.md) | [日本語](sandbox.ja.md)

# Sandbox Configuration

draw.io crashes when exporting inside an OS sandbox. If your agent runs in a sandboxed environment, allow only the draw.io export command to run outside the sandbox.

## draw.io Executable Paths by OS

The examples below use the macOS path. On Linux or Windows, substitute the path for your environment.

| OS | Typical Executable Path |
|---|---|
| macOS | `/Applications/draw.io.app/Contents/MacOS/draw.io` |
| Linux | `/usr/bin/drawio` or `/snap/bin/drawio` |
| Windows | `C:\Program Files\draw.io\draw.io.exe` |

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

## Antigravity

In interactive Antigravity sessions, the agent prompts for permission when running `draw.io -x` outside the sandbox. Choosing "Always allow" generalizes approval by command prefix (`draw.io -x`) for subsequent exports.

## Important Caveat

These exceptions apply only when the draw.io command is invoked by itself. Chaining it with other commands via `&&`, `;`, pipes, or newlines forces it back into the sandbox (or breaks prefix auto-approval) and causes the export to fail.
