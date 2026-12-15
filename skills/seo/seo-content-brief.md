---
type: Agent Skill
title: seo-content-brief
description: "Writers can use this output as an evidence-based brief for a new page or as a targeted improvement plan for an existing one. It compares current results, scores content gaps, allocates section lengths, sets keyword placement guidance, and chooses a page-type template."
resource: "https://github.com/AgriciDaniel/claude-seo/blob/0c5d0097cb25bb0627ba2fc376bf7d569e9bc692/skills/seo-content-brief/SKILL.md"
tags: [seo, installed]
timestamp: 2026-11-14T00:00:00Z
category: seo
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
---

Writers can use this output as an evidence-based brief for a new page or as a targeted improvement plan for an existing one. It compares current results, scores content gaps, allocates section lengths, sets keyword placement guidance, and chooses a page-type template.

# When to use

Writers can use this output as an evidence-based brief for a new page or as a targeted improvement plan for an existing one. It compares current results, scores content gaps, allocates section lengths, sets keyword placement guidance, and chooses a page-type template.

# Installed at

- `~/.claude/skills/seo-content-brief/SKILL.md`
- `~/.agents/skills/seo-content-brief/SKILL.md`
- `~/.gemini/config/skills/seo-content-brief` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

MIT

# Trust notes

Fetches an existing page and competitor or SERP context, then writes a brief. Live result data and suggested keyword densities are planning inputs, not guarantees of ranking. v2.5.0 drops density targets in favour of keyword placement and no longer treats image alt text as a keyword slot.

# Install / update

```text
`npx -y skills@1.5.18 add AgriciDaniel/claude-seo --skill seo-content-brief -g -a claude-code -y --copy`
```

# Upstream revision

The brief drops optional Ahrefs guidance. DataForSEO remains the optional paid SERP source. [Verified source at `0c5d009`](https://github.com/AgriciDaniel/claude-seo/blob/0c5d0097cb25bb0627ba2fc376bf7d569e9bc692/skills/seo-content-brief/SKILL.md).

# Citations

[1] [seo-content-brief source](https://github.com/AgriciDaniel/claude-seo/blob/0c5d0097cb25bb0627ba2fc376bf7d569e9bc692/skills/seo-content-brief/SKILL.md)

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Category index: [/skills/seo/index.md](/skills/seo/index.md)
