---
type: Agent Skill
title: find-skills
description: "Find installable agent skills on skills.sh when the user asks for one. Review source reputation and install counts before suggesting install commands."
resource: "https://github.com/vercel-labs/skills/blob/e9ba77b1deffb02d64a342e2d1e9597da813c8c2/skills/find-skills/SKILL.md"
tags: [development, installed, workflow]
timestamp: 2026-07-16T00:00:00Z
category: development
group: Workflow and discovery
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
---

Discover and install agent skills from the open skills ecosystem (skills.sh / `npx skills`) when the user asks for an installable skill.

# When to use

Use when the user asks to find or install a skill, asks whether one exists for a task, or asks to extend an agent with installable skills.

# Installed at

- `~/.claude/skills/find-skills/SKILL.md`
- `~/.agents/skills/find-skills/SKILL.md`
- `~/.gemini/config/skills/find-skills` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

MIT. [Repository license](https://github.com/vercel-labs/skills/blob/589a5553fa12fdb489a2b551c3a289f4db7ad4c4/LICENSE).

# Trust notes

Instruction-only skill. During use it runs `npx skills find` / `npx skills add`, which clones GitHub sources and writes into skill directories. Skills.sh: Gen Safe, Socket 0 alerts, Snyk Med Risk. Do not install candidates without a trust pass (install count, publisher, and audit badges). Still follow Boncom [`install-and-update`](/playbooks/install-and-update.md) before adopting anything globally.

# Install / update

```text
npx -y skills@1.5.18 add vercel-labs/skills --skill find-skills -g -a claude-code -y --copy
```

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Install playbook: [/playbooks/install-and-update.md](/playbooks/install-and-update.md)
- Category index: [/skills/development/index.md](/skills/development/index.md)

# Upstream revision

Treats search results as untrusted metadata, adds source and audit checks, and asks for confirmation before installation. The installed copy retains the local `npx skills check` entry. [Verified source at `e9ba77b`](https://github.com/vercel-labs/skills/blob/e9ba77b1deffb02d64a342e2d1e9597da813c8c2/skills/find-skills/SKILL.md).

# Citations

[1] [find-skills source](https://github.com/vercel-labs/skills/blob/e9ba77b1deffb02d64a342e2d1e9597da813c8c2/skills/find-skills/SKILL.md)
