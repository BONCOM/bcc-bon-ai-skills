---
type: Agent Skill
title: seo-firecrawl
description: "Choose Firecrawl when an audit needs JavaScript-rendered scraping, URL discovery, a site map, broken-link coverage, or a larger crawl than the base fetcher can provide. This extension exposes crawl, map, scrape, and in-site search operations."
resource: "https://github.com/AgriciDaniel/claude-seo/blob/main/extensions/firecrawl/skills/seo-firecrawl/SKILL.md"
tags: [seo, installed]
timestamp: 2026-11-20T00:00:00Z
category: seo
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
---

Choose Firecrawl when an audit needs JavaScript-rendered scraping, URL discovery, a site map, broken-link coverage, or a larger crawl than the base fetcher can provide. This extension exposes crawl, map, scrape, and in-site search operations.

# When to use

Choose Firecrawl when an audit needs JavaScript-rendered scraping, URL discovery, a site map, broken-link coverage, or a larger crawl than the base fetcher can provide. This extension exposes crawl, map, scrape, and in-site search operations.

# Installed at

- `~/.claude/skills/seo-firecrawl/SKILL.md`
- `~/.agents/skills/seo-firecrawl/SKILL.md`
- `~/.gemini/config/skills/seo-firecrawl` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

MIT

# Trust notes

Requires the Firecrawl extension, MCP server, and service credentials. Calls an external crawling service that sends target URLs and retrieved page content outside the local machine.

# Install / update

```text
npx -y skills@1.5.18 add https://github.com/AgriciDaniel/claude-seo/tree/main/extensions/firecrawl/skills/seo-firecrawl --skill seo-firecrawl -g -a claude-code -y --copy
```

# Upstream revision

Updates the extension metadata to version 2.7.1. [Verified source at `ab9fe9f`](https://github.com/AgriciDaniel/claude-seo/blob/ab9fe9f15fc835683e1b22cb78ffa6547cfe6bf6/extensions/firecrawl/skills/seo-firecrawl/SKILL.md).

# Citations

[1] [seo-firecrawl source](https://github.com/AgriciDaniel/claude-seo/blob/main/extensions/firecrawl/skills/seo-firecrawl/SKILL.md)

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Category index: [/skills/seo/index.md](/skills/seo/index.md)
