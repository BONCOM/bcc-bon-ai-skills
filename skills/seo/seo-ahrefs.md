---
type: Agent Skill
title: seo-ahrefs
description: "Historical Ahrefs extension for domain metrics, referring domains, backlinks, anchors, and keywords. Claude SEO 3.0.0 retired this extension."
resource: "https://github.com/AgriciDaniel/claude-seo/blob/ab9fe9f15fc835683e1b22cb78ffa6547cfe6bf6/extensions/ahrefs/skills/seo-ahrefs/SKILL.md"
tags: [seo, installed, retired-upstream]
timestamp: 2026-11-20T00:00:00Z
category: seo
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
---

Ahrefs domain metrics, referring domains, backlinks, anchors, organic keywords, and Content Explorer results are the scope of this extension. It pairs paid Ahrefs evidence with `seo-backlinks` so cross-source discrepancies remain visible.

# When to use

Ahrefs domain metrics, referring domains, backlinks, anchors, organic keywords, and Content Explorer results are the scope of this extension. It pairs paid Ahrefs evidence with `seo-backlinks` so cross-source discrepancies remain visible.

# Installed at

- `~/.claude/skills/seo-ahrefs/SKILL.md`
- `~/.agents/skills/seo-ahrefs/SKILL.md`
- `~/.gemini/config/skills/seo-ahrefs` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

MIT

# Trust notes

The historical extension requires Node.js 22+, an Ahrefs API token, and the official `@ahrefs/mcp` server. It calls paid Ahrefs services.

# Install / update

Existing installations can be compared with the historical source below. Review any retirement or replacement through the catalog.

# Upstream revision

Claude SEO 3.0.0 removed the Ahrefs extension. The installed files match the preserved historical snapshot. [Historical source at `ab9fe9f`](https://github.com/AgriciDaniel/claude-seo/blob/ab9fe9f15fc835683e1b22cb78ffa6547cfe6bf6/extensions/ahrefs/skills/seo-ahrefs/SKILL.md). [Removal in Claude SEO 3.0.0](https://github.com/AgriciDaniel/claude-seo/commit/e878b34556f4938158c740868e9eb93a08ccff88).

# Citations

[1] [seo-ahrefs source](https://github.com/AgriciDaniel/claude-seo/blob/ab9fe9f15fc835683e1b22cb78ffa6547cfe6bf6/extensions/ahrefs/skills/seo-ahrefs/SKILL.md)

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Category index: [/skills/seo/index.md](/skills/seo/index.md)
