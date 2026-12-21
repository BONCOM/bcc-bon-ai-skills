---
type: Agent Skill
title: archify
description: "Render and validate interactive architecture, workflow, sequence, and data-flow diagrams."
resource: "https://github.com/tt-a1i/archify/blob/ad52098b526890ccdf8e7a535795ebea145f419e/archify/SKILL.md"
tags: [development, installed]
timestamp: 2026-12-14T02:42:20Z
category: development
group: Frontend and UI
license: Apache-2.0
available_in: Cursor, Claude Code, Codex and Antigravity
---

Render and validate interactive architecture, workflow, sequence, and data-flow diagrams.

# When to use

Use when a diagram needs repository evidence, drill-down details, or an interactive standalone HTML export.

# Installed at

- `~/.agents/skills/archify/SKILL.md` for Codex and Cursor.
- `~/.claude/skills/archify/SKILL.md` for Claude Code.
- `~/.gemini/config/skills/archify/SKILL.md` for Antigravity.

# Trust notes

The bundled Node CLI reads local source for code-backed diagrams. Some features can fetch icons or check upstream releases. Persistent mode changes require an explicit user request.

# Install and update

Review the upstream skill before applying an update. The Skills CLI tracks the source revision.

```bash
npx -y skills@1.10.1 add https://github.com/tt-a1i/archify/tree/main/archify --skill archify -g -a claude-code -a codex -a cursor -y
mkdir -p ~/.gemini/config/skills
if [ ! -e ~/.gemini/config/skills/archify ] && [ ! -L ~/.gemini/config/skills/archify ]; then
  ln -s ~/.agents/skills/archify ~/.gemini/config/skills/archify
fi
```

# Upstream revision

Version 3.4.0 adds repository-backed drafting sessions, Kotlin code analysis, and Excalidraw export. The bundled CLI validated and rendered the upstream architecture example. [Verified source at `ad52098`](https://github.com/tt-a1i/archify/blob/ad52098b526890ccdf8e7a535795ebea145f419e/archify/SKILL.md).

# Sources

[Verified upstream revision](https://github.com/tt-a1i/archify/blob/ad52098b526890ccdf8e7a535795ebea145f419e/archify/SKILL.md)
