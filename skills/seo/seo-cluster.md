---
type: Agent Skill
title: seo-cluster
description: "Keyword groups based on overlapping Google top-ten results are the input to this skill's hub-and-spoke planning. It produces cluster plans, internal-link matrices, and interactive maps; content creation is optional and separate."
resource: "https://github.com/AgriciDaniel/claude-seo/blob/main/skills/seo-cluster/SKILL.md"
tags: [seo, installed]
timestamp: 2026-11-20T00:00:00Z
category: seo
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
---

Keyword groups based on overlapping Google top-ten results are the input to this skill's hub-and-spoke planning. It produces cluster plans, internal-link matrices, and interactive maps; content creation is optional and separate.

# When to use

Keyword groups based on overlapping Google top-ten results are the input to this skill's hub-and-spoke planning. It produces cluster plans, internal-link matrices, and interactive maps; content creation is optional and separate.

# Installed at

- `~/.claude/skills/seo-cluster/SKILL.md`
- `~/.agents/skills/seo-cluster/SKILL.md`
- `~/.gemini/config/skills/seo-cluster` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

MIT

# Trust notes

Uses shared scripts and live SERP data to compare result overlap, then writes planning and visualization artifacts. Optional execution delegates to `claude-blog` only if that separate tool is installed (v2.5.0 also detects it as a `blog-write` plugin skill) and otherwise writes content briefs. v2.5.0 escapes SERP data before embedding it in `cluster-map.html`, so a fetched title cannot break out of the script block.

# Install / update

```text
`npx -y skills@1.5.18 add AgriciDaniel/claude-seo --skill seo-cluster -g -a claude-code -y --copy`
```

# Upstream revision

Computes reproducible URL overlap from saved organic results and marks pairs with insufficient evidence. [Verified source at `ab9fe9f`](https://github.com/AgriciDaniel/claude-seo/blob/ab9fe9f15fc835683e1b22cb78ffa6547cfe6bf6/skills/seo-cluster/SKILL.md).

# Citations

[1] [seo-cluster source](https://github.com/AgriciDaniel/claude-seo/blob/main/skills/seo-cluster/SKILL.md)

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Category index: [/skills/seo/index.md](/skills/seo/index.md)
