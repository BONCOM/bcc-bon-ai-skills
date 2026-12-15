---
type: Agent Skill
title: seo-plan
description: "SEO strategy for a new or existing site is different from an issue audit, and this skill handles that planning work. It captures goals and constraints, reviews competitors, designs information architecture and internal links, and turns industry templates into a phased roadmap."
resource: "https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/skills/seo-plan/SKILL.md"
tags: [seo, installed]
timestamp: 2026-11-20T00:00:00Z
category: seo
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
---

SEO strategy for a new or existing site is different from an issue audit, and this skill handles that planning work. It captures goals and constraints, reviews competitors, designs information architecture and internal links, and turns industry templates into a phased roadmap.

# When to use

SEO strategy for a new or existing site is different from an issue audit, and this skill handles that planning work. It captures goals and constraints, reviews competitors, designs information architecture and internal links, and turns industry templates into a phased roadmap.

# Installed at

- `~/.claude/skills/seo-plan/SKILL.md`
- `~/.agents/skills/seo-plan/SKILL.md`
- `~/.gemini/config/skills/seo-plan` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

MIT

# Trust notes

Fetches the current site and competitor evidence when URLs are supplied and writes planning output. Keyword and authority estimates depend on whichever live-data extensions are configured.

# Install / update

```text
`npx -y skills@1.5.18 add AgriciDaniel/claude-seo --skill seo-plan -g -a claude-code -y --copy`
```

# Upstream revision

The 3.0.0 release updates the version in the skill front matter. [Verified source at `e878b34`](https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/skills/seo-plan/SKILL.md).

# Citations

[1] [seo-plan source](https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/skills/seo-plan/SKILL.md)

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Category index: [/skills/seo/index.md](/skills/seo/index.md)
