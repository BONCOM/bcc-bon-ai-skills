---
type: Agent Skill
title: seo-programmatic
description: "Pages generated at scale from CSV, JSON, an API, or a database need this planning and audit process. It evaluates record uniqueness and freshness, designs URL and template rules, automates internal-link planning, and sets thin-content and index-bloat gates before rollout."
resource: "https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/skills/seo-programmatic/SKILL.md"
tags: [seo, installed]
timestamp: 2026-11-20T00:00:00Z
category: seo
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
---

Pages generated at scale from CSV, JSON, an API, or a database need this planning and audit process. It evaluates record uniqueness and freshness, designs URL and template rules, automates internal-link planning, and sets thin-content and index-bloat gates before rollout.

# When to use

Pages generated at scale from CSV, JSON, an API, or a database need this planning and audit process. It evaluates record uniqueness and freshness, designs URL and template rules, automates internal-link planning, and sets thin-content and index-bloat gates before rollout.

# Installed at

- `~/.claude/skills/seo-programmatic/SKILL.md`
- `~/.agents/skills/seo-programmatic/SKILL.md`
- `~/.gemini/config/skills/seo-programmatic` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

MIT

# Trust notes

May read local datasets or inspect supplied API and database shapes. It produces an architecture or audit and does not bulk-publish pages; credentials for live data sources remain project-specific.

# Install / update

```text
`npx -y skills@1.5.18 add AgriciDaniel/claude-seo --skill seo-programmatic -g -a claude-code -y --copy`
```

# Upstream revision

The 3.0.0 release updates the version in the skill front matter. [Verified source at `e878b34`](https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/skills/seo-programmatic/SKILL.md).

# Citations

[1] [seo-programmatic source](https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/skills/seo-programmatic/SKILL.md)

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Category index: [/skills/seo/index.md](/skills/seo/index.md)
