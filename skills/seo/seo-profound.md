---
type: Agent Skill
title: seo-profound
description: "Time-series brand citation rates, prompt coverage, co-cited competitors, and spike or drop alerts across ChatGPT and Perplexity come from Profound. The extension complements point-in-time vendor checks by making weekly and monthly citation trends the primary evidence."
resource: "https://github.com/AgriciDaniel/claude-seo/blob/main/extensions/profound/skills/seo-profound/SKILL.md"
tags: [seo, installed]
timestamp: 2026-11-20T00:00:00Z
category: seo
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
---

Time-series brand citation rates, prompt coverage, co-cited competitors, and spike or drop alerts across ChatGPT and Perplexity come from Profound. The extension complements point-in-time vendor checks by making weekly and monthly citation trends the primary evidence.

# When to use

Time-series brand citation rates, prompt coverage, co-cited competitors, and spike or drop alerts across ChatGPT and Perplexity come from Profound. The extension complements point-in-time vendor checks by making weekly and monthly citation trends the primary evidence.

# Installed at

- `~/.claude/skills/seo-profound/SKILL.md`
- `~/.agents/skills/seo-profound/SKILL.md`
- `~/.gemini/config/skills/seo-profound` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

MIT

# Trust notes

Requires `PROFOUND_API_KEY` and the Profound extension. Calls a paid external API for tracked prompts and brand-mention history; brand and prompt sets leave the local environment.

# Install / update

```text
npx -y skills@1.5.18 add https://github.com/AgriciDaniel/claude-seo/tree/main/extensions/profound/skills/seo-profound --skill seo-profound -g -a claude-code -y --copy
```

# Upstream revision

Version 2.7.1 documents a bundled API helper that reads its own credential and restricts requests to the vendor host. [Verified source at `ab9fe9f`](https://github.com/AgriciDaniel/claude-seo/blob/ab9fe9f15fc835683e1b22cb78ffa6547cfe6bf6/extensions/profound/skills/seo-profound/SKILL.md).

# Citations

[1] [seo-profound source](https://github.com/AgriciDaniel/claude-seo/blob/main/extensions/profound/skills/seo-profound/SKILL.md)

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Category index: [/skills/seo/index.md](/skills/seo/index.md)
