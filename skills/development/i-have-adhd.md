---
type: Agent Skill
title: i-have-adhd
description: "Lead with the next action, break multi-step work into short steps, and restate progress when context changes."
resource: "https://github.com/ayghri/i-have-adhd/blob/main/skills/i-have-adhd/SKILL.md"
tags: [development, installed]
timestamp: 2026-12-14T02:42:20Z
category: development
group: Workflow and discovery
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
---

Lead with the next action, break multi-step work into short steps, and restate progress when context changes.

# When to use

Use when explicitly asked for action-first, ADHD-friendly output. The formatting mode applies for the current session and ends when the user asks to stop.

# Installed at

- `~/.agents/skills/i-have-adhd/SKILL.md` for Codex and Cursor.
- `~/.claude/skills/i-have-adhd/SKILL.md` for Claude Code.
- `~/.gemini/config/skills/i-have-adhd/SKILL.md` for Antigravity.

# Trust notes

The standalone package contains reply-formatting instructions. The installation exposes the named skill for on-demand use.

# Install and update

Review the upstream skill before applying an update. The Skills CLI tracks the source revision.

```bash
npx -y skills@1.10.1 add https://github.com/ayghri/i-have-adhd/tree/main/skills/i-have-adhd --skill i-have-adhd -g -a claude-code -a codex -a cursor -y
mkdir -p ~/.gemini/config/skills
if [ ! -e ~/.gemini/config/skills/i-have-adhd ] && [ ! -L ~/.gemini/config/skills/i-have-adhd ]; then
  ln -s ~/.agents/skills/i-have-adhd ~/.gemini/config/skills/i-have-adhd
fi
```

# Sources

[Verified upstream revision](https://github.com/ayghri/i-have-adhd/blob/658a9d0ff51e087300d864d8fa3569426337f997/skills/i-have-adhd/SKILL.md)
