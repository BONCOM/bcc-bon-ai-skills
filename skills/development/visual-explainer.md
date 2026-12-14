---
type: Agent Skill
title: visual-explainer
description: "Create HTML diagrams, illustrated technical explanations, slide decks, and visual reviews."
resource: "https://github.com/nicobailon/visual-explainer/blob/main/plugins/visual-explainer/SKILL.md"
tags: [development, installed]
timestamp: 2026-12-14T02:42:20Z
category: development
group: Frontend and UI
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
---

Create HTML diagrams, illustrated technical explanations, slide decks, and visual reviews.

# When to use

Use when a figure, interactive diagram, or slide is the clearest way to explain a plan, a code change, or a system.

# Installed at

- `~/.agents/skills/visual-explainer/SKILL.md` for Codex and Cursor.
- `~/.claude/skills/visual-explainer/SKILL.md` for Claude Code.
- `~/.gemini/config/skills/visual-explainer/SKILL.md` for Antigravity.

# Trust notes

The skill includes a local Node renderer, templates, and browser checks. Some output uses CDN assets. The standalone rendering workflow runs directly from the installed skill folder.

# Install and update

Review the upstream skill before applying an update. The Skills CLI tracks the source revision.

```bash
npx -y skills@1.10.1 add https://github.com/nicobailon/visual-explainer/tree/main/plugins/visual-explainer --skill visual-explainer -g -a claude-code -a codex -a cursor -y
mkdir -p ~/.gemini/config/skills
if [ ! -e ~/.gemini/config/skills/visual-explainer ] && [ ! -L ~/.gemini/config/skills/visual-explainer ]; then
  ln -s ~/.agents/skills/visual-explainer ~/.gemini/config/skills/visual-explainer
fi
```

# Sources

[Verified upstream revision](https://github.com/nicobailon/visual-explainer/blob/916b21212eac7ed002d00ef5dd12695099775521/plugins/visual-explainer/SKILL.md)
