---
type: Agent Skill
title: seo-dataforseo
description: "Live SERPs, keyword volume and intent, backlinks, business listings, competitor data, image results, and measured AI mentions come from this extension. It routes among the DataForSEO MCP modules and labels the returned evidence as live vendor data."
resource: "https://github.com/AgriciDaniel/claude-seo/blob/f599db7b1f4dbc3208ae0991792fc4b52181290a/skills/seo-dataforseo/SKILL.md"
tags: [seo, installed]
timestamp: 2026-11-20T00:00:00Z
category: seo
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
---

Live SERPs, keyword volume and intent, backlinks, business listings, competitor data, image results, and measured AI mentions come from this extension. It routes among the DataForSEO MCP modules and labels the returned evidence as live vendor data.

# When to use

Live SERPs, keyword volume and intent, backlinks, business listings, competitor data, image results, and measured AI mentions come from this extension. It routes among the DataForSEO MCP modules and labels the returned evidence as live vendor data.

# Installed at

- `~/.claude/skills/seo-dataforseo/SKILL.md`
- `~/.agents/skills/seo-dataforseo/SKILL.md`
- `~/.gemini/config/skills/seo-dataforseo` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

MIT

# Trust notes

Requires the DataForSEO extension, MCP server, and paid credentials. Its 79+ tools make live billable API calls across SERP, backlink, content, merchant, and AI-visibility endpoints.

# Install / update

```text
`npx -y skills@1.5.18 add AgriciDaniel/claude-seo --skill seo-dataforseo -g -a claude-code -y --copy`
```

# Upstream revision

The cost reference records announced Google Organic SERP and AI Keyword Search Volume pricing changes and explains the billable extra results page. The separate cost-estimator script in the upstream runtime also changed. [Runtime change](https://github.com/AgriciDaniel/claude-seo/commit/f599db7b1f4dbc3208ae0991792fc4b52181290a). [Verified source at `f599db7`](https://github.com/AgriciDaniel/claude-seo/blob/f599db7b1f4dbc3208ae0991792fc4b52181290a/skills/seo-dataforseo/SKILL.md).

# Citations

[1] [seo-dataforseo source](https://github.com/AgriciDaniel/claude-seo/blob/f599db7b1f4dbc3208ae0991792fc4b52181290a/skills/seo-dataforseo/SKILL.md)

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Category index: [/skills/seo/index.md](/skills/seo/index.md)
