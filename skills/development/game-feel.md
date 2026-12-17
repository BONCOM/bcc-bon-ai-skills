---
type: Agent Skill
title: game-feel
description: "Tune action feedback and test overlapping hits, input during hit-stop, scene transitions, and reduced-motion settings."
resource: "https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/b845dddaeff22f9d6ba3ff69d383bd9b4de4b47e/skills/disciplines/game-feel/SKILL.md"
tags: [development, installed, game-ux]
timestamp: 2026-12-14T17:05:19Z
category: development
group: Game UX
license: Apache-2.0
available_in: Claude Code, Gemini CLI, Codex, and Antigravity
---

# When to use

Tune interaction feedback for selecting, succeeding, failing, and finishing a game action. Set feedback intensity, preserve input responsiveness, and validate it in playtests.

# Installed at

- `~/.claude/skills/game-feel/SKILL.md`
- `~/.agents/skills/game-feel/SKILL.md`
- `~/.gemini/config/skills/game-feel/SKILL.md`

# Trust notes

Markdown and engine-specific reference examples. Honor reduced motion and keep visual feedback nonessential to understanding game state.

License Apache-2.0. Verified the complete installed skill folder against the upstream revision below.

# Install or update

```bash
npx -y skills@1.5.18 add gamedev-skills/awesome-gamedev-agent-skills --skill game-feel -g -a claude-code gemini-cli codex -y --copy
ln -s ~/.claude/skills/game-feel ~/.gemini/config/skills/game-feel  # First install on Antigravity
```

# Upstream revision

Organizes feedback by event tier and adds measurable checks for overlapping hit-stop, scene changes, and reduced-motion settings. [Verified source at `b845ddd`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/b845dddaeff22f9d6ba3ff69d383bd9b4de4b47e/skills/disciplines/game-feel/SKILL.md).

# Sources

- [Upstream SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/b845dddaeff22f9d6ba3ff69d383bd9b4de4b47e/skills/disciplines/game-feel/SKILL.md)
- [Routing playbook](/playbooks/agent-selection.md)
