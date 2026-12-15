---
type: Agent Skill
title: seo-bing
description: "Bing Webmaster link data, Microsoft Copilot citation eligibility, and IndexNow submission to participating search engines are this extension's focus. It deliberately does not describe IndexNow as a Google indexing mechanism."
resource: "https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/extensions/bing-webmaster/skills/seo-bing/SKILL.md"
tags: [seo, installed]
timestamp: 2026-11-20T00:00:00Z
category: seo
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
---

Bing Webmaster link data, Microsoft Copilot citation eligibility, and IndexNow submission to participating search engines are this extension's focus. It deliberately does not describe IndexNow as a Google indexing mechanism.

# When to use

Bing Webmaster link data, Microsoft Copilot citation eligibility, and IndexNow submission to participating search engines are this extension's focus. It deliberately does not describe IndexNow as a Google indexing mechanism.

# Installed at

- `~/.claude/skills/seo-bing/SKILL.md`
- `~/.agents/skills/seo-bing/SKILL.md`
- `~/.gemini/config/skills/seo-bing` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

MIT

# Trust notes

Requires `BING_WEBMASTER_API_KEY`; URL submission also needs a published `INDEXNOW_KEY`. Shared scripts call Bing Webmaster and can submit single or batched URLs to IndexNow, which is a mutable external action. v2.6.2 (2026-11-14): the skill ships with the claude-seo plugin; `extensions/bing-webmaster/install.sh` now only stores `BING_WEBMASTER_API_KEY`, `INDEXNOW_KEY` and `INDEXNOW_KEY_LOCATION` in `~/.claude/settings.json`.

# Install / update

```text
npx -y skills@1.5.18 add https://github.com/AgriciDaniel/claude-seo/tree/main/extensions/bing-webmaster/skills/seo-bing --skill seo-bing -g -a claude-code -y --copy
```

# Upstream revision

Version 3.0.0 routes competitor comparisons to DataForSEO and keeps Bing Webmaster data scoped to verified properties. [Verified source at `e878b34`](https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/extensions/bing-webmaster/skills/seo-bing/SKILL.md).

# Citations

[1] [seo-bing source](https://github.com/AgriciDaniel/claude-seo/blob/e878b34556f4938158c740868e9eb93a08ccff88/extensions/bing-webmaster/skills/seo-bing/SKILL.md)

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Category index: [/skills/seo/index.md](/skills/seo/index.md)
