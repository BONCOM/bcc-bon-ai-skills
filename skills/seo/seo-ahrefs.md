---
type: Agent Skill
title: seo-ahrefs
description: "Ahrefs domain metrics, referring domains, backlinks, anchors, organic keywords, and Content Explorer results are the scope of this extension. It pairs paid Ahrefs evidence with `seo-backlinks` so cross-source discrepancies remain visible."
resource: "https://github.com/AgriciDaniel/claude-seo/blob/main/extensions/ahrefs/skills/seo-ahrefs/SKILL.md"
tags: [seo, installed]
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

Requires Node 18+, an Ahrefs API token, and the official `@ahrefs/mcp` server installed by the repository extension script. Calls paid, live Ahrefs services and does not work from the skill file alone.

# Install / update

```text
npx -y skills@1.5.18 add https://github.com/AgriciDaniel/claude-seo/tree/main/extensions/ahrefs/skills/seo-ahrefs --skill seo-ahrefs -g -a claude-code -y --copy
```

# Upstream revision

Version 2.7.1 raises the required Node.js version to 22 for the Ahrefs MCP server. [Verified source at `ab9fe9f`](https://github.com/AgriciDaniel/claude-seo/blob/ab9fe9f15fc835683e1b22cb78ffa6547cfe6bf6/extensions/ahrefs/skills/seo-ahrefs/SKILL.md).

# Citations

[1] [seo-ahrefs source](https://github.com/AgriciDaniel/claude-seo/blob/main/extensions/ahrefs/skills/seo-ahrefs/SKILL.md)

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Category index: [/skills/seo/index.md](/skills/seo/index.md)
