---
type: Agent Skill
title: game-ui-ux
description: "Design and verify game HUDs, menus, controls, and pause overlays. Check controller focus, safe areas after rotation, touch targets, and readability."
resource: "https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/6ca41c9734d9cceac8fd87092523d89d8dbe9793/skills/disciplines/game-ui-ux/SKILL.md"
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

Refreshes Godot 4.7–4.8 examples for window and safe-area changes, modal focus restoration and menu-stack input. Adds checks for rotation and controller navigation on target hardware. [Verified source at `6ca41c9`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/6ca41c9734d9cceac8fd87092523d89d8dbe9793/skills/disciplines/game-ui-ux/SKILL.md).

# Sources

- [Upstream SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/6ca41c9734d9cceac8fd87092523d89d8dbe9793/skills/disciplines/game-ui-ux/SKILL.md)
- [Routing playbook](/playbooks/agent-selection.md)
