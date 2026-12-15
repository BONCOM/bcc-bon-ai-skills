---
type: Agent Skill
title: seo
description: "Start here when an SEO request spans several disciplines or the right specialist is unclear. The skill detects the business type, routes work to installed specialists, and combines technical, content, schema, image, local, AI-search, and performance findings."
resource: "https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/skills/seo/SKILL.md"
tags: [seo, installed]
timestamp: 2026-11-20T00:00:00Z
category: seo
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
---

Start here when an SEO request spans several disciplines or the right specialist is unclear. The skill detects the business type, routes work to installed specialists, and combines technical, content, schema, image, local, AI-search, and performance findings.

# When to use

Start here when an SEO request spans several disciplines or the right specialist is unclear. The skill detects the business type, routes work to installed specialists, and combines technical, content, schema, image, local, AI-search, and performance findings.

# Installed at

- `~/.claude/skills/seo/SKILL.md`
- `~/.agents/skills/seo/SKILL.md`
- `~/.gemini/config/skills/seo` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

MIT

# Trust notes

The standalone skill folder contains instructions and references. Workflows that call helper scripts require the corresponding Claude SEO runtime, and vendor workflows require the relevant extension and credentials. Use only staging access headers supplied for the target site. Requests carrying those headers use raw HTTP and strip them on cross-origin redirects.

# Install / update

```text
`npx -y skills@1.5.18 add AgriciDaniel/claude-seo --skill seo -g -a claude-code -y --copy`
```

# Upstream revision

Version 3.0.0 keeps Bing Webmaster and Common Crawl in backlink routing and uses DataForSEO for paid data. It removes commands for retired vendor integrations. [Verified source at `e878b34`](https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/skills/seo/SKILL.md).

# Citations

[1] [seo source](https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/skills/seo/SKILL.md)

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Category index: [/skills/seo/index.md](/skills/seo/index.md)
