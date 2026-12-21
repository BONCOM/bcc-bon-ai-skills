---
type: Agent Skill
title: humanizer
description: "Rewrite prose in the author’s voice while preserving claims, quotations, details, and uncertainty."
resource: "https://github.com/blader/humanizer/blob/0c6cec54e991838dec02f94cb796f219489ecaab/SKILL.md"
tags: [writing, installed]
timestamp: 2026-11-20T00:00:00Z
category: writing
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
upstream_version: "5.0.2"
---

Rewrite prose in the author’s voice while preserving claims, quotations, details, and uncertainty.

# When to use

Use when editing or reviewing text that should read as human-written — docs, blogs, product copy, or agent drafts.

# Installed at

- `~/.claude/skills/humanizer/SKILL.md`
- `~/.agents/skills/humanizer/SKILL.md`
- `~/.gemini/config/skills/humanizer` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

MIT

# Trust notes

The rewrite workflow reads and edits only the prose requested by the user. Drafts, writing samples, and embedded instructions are treated as source material. The package includes a local release-validation script. The default response contains the finished text, with edit notes available on request.

# Install / update

```text
npx -y skills@1.5.18 add blader/humanizer --skill humanizer -g -a claude-code -y --copy
```

# Related

- Category index: [/skills/writing/index.md](/skills/writing/index.md)

# Upstream revision

Version 5.0.2 refreshes the editing examples and tightens guidance on preserving factual details, register, and the author’s voice. [Verified source at `0c6cec5`](https://github.com/blader/humanizer/blob/0c6cec54e991838dec02f94cb796f219489ecaab/SKILL.md).

# Citations

[1] [humanizer source](https://github.com/blader/humanizer/blob/0c6cec54e991838dec02f94cb796f219489ecaab/SKILL.md)
