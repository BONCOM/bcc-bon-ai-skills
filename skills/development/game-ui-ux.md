---
type: Agent Skill
title: game-ui-ux
description: "Design and verify game HUDs, menus, controls, and pause overlays. Check controller focus, safe areas after rotation, touch targets, and readability."
resource: "https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/a7b03e9c1e58e192f8154dc1e12d960568842ffe/skills/disciplines/game-ui-ux/SKILL.md"
tags: [development, installed, game-ux]
timestamp: 2026-12-14T17:05:19Z
category: development
group: Game UX
license: Apache-2.0
available_in: Claude Code, Gemini CLI, Codex, and Antigravity
---

# When to use

Design and verify game HUDs, menus, controls, and pause overlays. Check focus, touch and controller navigation, safe areas, and whether important information survives narrow screens.

# Installed at

- `~/.claude/skills/game-ui-ux/SKILL.md`
- `~/.agents/skills/game-ui-ux/SKILL.md`
- `~/.gemini/config/skills/game-ui-ux/SKILL.md`

# Trust notes

Markdown and examples for multiple engines. Use the project's existing engine and UI stack.

License Apache-2.0. Verified the complete installed skill folder against the upstream revision below.

# Install or update

```bash
npx -y skills@1.5.18 add gamedev-skills/awesome-gamedev-agent-skills --skill game-ui-ux -g -a claude-code gemini-cli codex -y --copy
ln -s ~/.claude/skills/game-ui-ux ~/.gemini/config/skills/game-ui-ux  # First install on Antigravity
```

# Upstream revision

Updates the Unity Input System reference and records that Unity 6.7 LTS ships it with the editor. [Verified source at `a7b03e9`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/a7b03e9c1e58e192f8154dc1e12d960568842ffe/skills/disciplines/game-ui-ux/SKILL.md).

# Sources

- [Upstream SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/a7b03e9c1e58e192f8154dc1e12d960568842ffe/skills/disciplines/game-ui-ux/SKILL.md)
- [Routing playbook](/playbooks/agent-selection.md)
