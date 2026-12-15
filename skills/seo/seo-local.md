---
type: Agent Skill
title: seo-local
description: "Website-level local SEO belongs here: business-type detection, NAP consistency, citations, reviews, location pages, local schema, service areas, and multi-location structure. Checks adjust for brick-and-mortar, service-area, and hybrid businesses and for the detected industry."
resource: "https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/skills/seo-local/SKILL.md"
tags: [seo, installed]
timestamp: 2026-11-20T00:00:00Z
category: seo
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
---

Website-level local SEO belongs here: business-type detection, NAP consistency, citations, reviews, location pages, local schema, service areas, and multi-location structure. Checks adjust for brick-and-mortar, service-area, and hybrid businesses and for the detected industry.

# When to use

Website-level local SEO belongs here: business-type detection, NAP consistency, citations, reviews, location pages, local schema, service areas, and multi-location structure. Checks adjust for brick-and-mortar, service-area, and hybrid businesses and for the detected industry.

# Installed at

- `~/.claude/skills/seo-local/SKILL.md`
- `~/.agents/skills/seo-local/SKILL.md`
- `~/.gemini/config/skills/seo-local` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

MIT

# Trust notes

Fetches the business site and public citation or review evidence. API-based map and profile checks belong to `seo-maps`; this skill does not edit a Google Business Profile.

# Install / update

```text
`npx -y skills@1.5.18 add AgriciDaniel/claude-seo --skill seo-local -g -a claude-code -y --copy`
```

# Upstream revision

The 3.0.0 release updates the version in the skill front matter. [Verified source at `e878b34`](https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/skills/seo-local/SKILL.md).

# Citations

[1] [seo-local source](https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/skills/seo-local/SKILL.md)

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Category index: [/skills/seo/index.md](/skills/seo/index.md)
