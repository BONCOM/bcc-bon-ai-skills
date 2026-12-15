---
type: Agent Skill
title: seo-backlinks
description: "Review backlink profiles, anchor text, link gaps, and disavow evidence using Common Crawl, verified link checks, Bing Webmaster, or paid DataForSEO."
resource: "https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/skills/seo-backlinks/SKILL.md"
tags: [seo, installed]
timestamp: 2026-11-20T00:00:00Z
category: seo
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
---

Review backlink profiles, anchor text, link gaps, and disavow evidence using Common Crawl, verified link checks, Bing Webmaster, or paid DataForSEO.

# When to use

Review backlink profiles, anchor text, link gaps, and disavow evidence using Common Crawl, verified link checks, Bing Webmaster, or paid DataForSEO.

# Installed at

- `~/.claude/skills/seo-backlinks/SKILL.md`
- `~/.agents/skills/seo-backlinks/SKILL.md`
- `~/.gemini/config/skills/seo-backlinks` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

MIT

# Trust notes

Shared scripts can use Bing credentials, query Common Crawl, crawl known backlink URLs, and call DataForSEO through its MCP integration. The skill drafts disavow recommendations for review.

# Install / update

```text
`npx -y skills@1.5.18 add AgriciDaniel/claude-seo --skill seo-backlinks -g -a claude-code -y --copy`
```

# Upstream revision

Version 3.0.0 removes Moz and Keywords Everywhere. DataForSEO supplies paid scoring inputs. Bing covers registered properties, and Common Crawl provides domain-level metrics. [Verified source at `e878b34`](https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/skills/seo-backlinks/SKILL.md).

# Citations

[1] [seo-backlinks source](https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/skills/seo-backlinks/SKILL.md)

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Category index: [/skills/seo/index.md](/skills/seo/index.md)
