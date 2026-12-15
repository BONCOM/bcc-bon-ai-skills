---
type: Agent Skill
title: seo-geo
description: "AI Overviews, ChatGPT search, Perplexity, and similar answer surfaces are the focus of this visibility review. It checks crawler access, brand mentions, `llms.txt`, passage citability, and platform signals while treating Google's GEO guidance as ordinary SEO fundamentals where the primary source say"
resource: "https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/skills/seo-geo/SKILL.md"
tags: [seo, installed]
timestamp: 2026-11-20T00:00:00Z
category: seo
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
---

AI Overviews, ChatGPT search, Perplexity, and similar answer surfaces are the focus of this visibility review. It checks crawler access, brand mentions, `llms.txt`, passage citability, and platform signals while treating Google's GEO guidance as ordinary SEO fundamentals where the primary source says so.

# When to use

AI Overviews, ChatGPT search, Perplexity, and similar answer surfaces are the focus of this visibility review. It checks crawler access, brand mentions, `llms.txt`, passage citability, and platform signals while treating Google's GEO guidance as ordinary SEO fundamentals where the primary source says so.

# Installed at

- `~/.claude/skills/seo-geo/SKILL.md`
- `~/.agents/skills/seo-geo/SKILL.md`
- `~/.gemini/config/skills/seo-geo` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

MIT

# Trust notes

Fetches the audited site, robots files, and public documentation; optional brand-visibility evidence may come from other configured vendor skills. No base API key is required.

# Install / update

```text
`npx -y skills@1.5.18 add AgriciDaniel/claude-seo --skill seo-geo -g -a claude-code -y --copy`
```

# Upstream revision

Version 3.0.0 reserves live assistant visibility labels and scored results for measured DataForSEO outputs. WebSearch supports qualitative checks. [Verified source at `e878b34`](https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/skills/seo-geo/SKILL.md).

# Citations

[1] [seo-geo source](https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/skills/seo-geo/SKILL.md)

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Category index: [/skills/seo/index.md](/skills/seo/index.md)
