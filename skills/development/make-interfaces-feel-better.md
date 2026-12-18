---
type: Agent Skill
title: make-interfaces-feel-better
description: "Polish an existing interface by checking control states, feedback, motion, typography, icons, and surfaces."
resource: "https://github.com/jakubkrehel/make-interfaces-feel-better/blob/2a1d3affe5ba207b68e084feef52b3254e9f7485/skills/make-interfaces-feel-better/SKILL.md"
tags: [development, installed, frontend-and-ui]
timestamp: 2026-11-20T14:45:10-07:00
category: development
group: Frontend and UI
license: MIT
available_in: Claude Code, Gemini CLI, Codex, and Antigravity
---

# When to use

Polish an existing interface by checking control states, feedback, motion, typography, icons, and surfaces.

# Installed at

- `~/.claude/skills/make-interfaces-feel-better/SKILL.md`
- `~/.agents/skills/make-interfaces-feel-better/SKILL.md`
- `~/.gemini/config/skills/make-interfaces-feel-better/SKILL.md`

# Trust notes

The MIT-licensed package contains Markdown guides and display metadata. Apply changes through the project's existing component and token system. Use rendered states to confirm the improvement.

# Install or update

```bash
npx -y skills@1.5.18 add jakubkrehel/make-interfaces-feel-better --skill make-interfaces-feel-better -g -a claude-code gemini-cli codex -y --copy
ln -s ~/.claude/skills/make-interfaces-feel-better ~/.gemini/config/skills/make-interfaces-feel-better  # First install on Antigravity
```

# Upstream revision

The skill now starts with the interaction that feels wrong and routes the review by symptom. New guides cover control states, async feedback, and quick or full reviews. The motion guidance emphasizes input frequency and reduced motion. [Verified source at `2a1d3af`](https://github.com/jakubkrehel/make-interfaces-feel-better/blob/2a1d3affe5ba207b68e084feef52b3254e9f7485/skills/make-interfaces-feel-better/SKILL.md).

# Sources

- [Upstream SKILL.md](https://github.com/jakubkrehel/make-interfaces-feel-better/blob/2a1d3affe5ba207b68e084feef52b3254e9f7485/skills/make-interfaces-feel-better/SKILL.md)
- [Routing playbook](/playbooks/agent-selection.md)
