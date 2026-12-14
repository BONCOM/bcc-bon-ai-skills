---
type: Agent Skill
title: modern-web-guidance
description: "Look up browser support and fallbacks for responsive layouts, typography, forms, and native components such as rating controls, tooltips, and skeletons."
resource: "https://github.com/GoogleChrome/modern-web-guidance/blob/f86bda736bdb4cf7391e097b74adb0c2c8b700d0/skills/modern-web-guidance/SKILL.md"
tags: [development, installed, frontend-and-ui]
timestamp: 2026-12-14T17:05:19Z
category: development
group: Frontend and UI
license: Apache-2.0
available_in: Claude Code, Gemini CLI, Codex, and Antigravity
---

# When to use

Look up browser support and fallbacks for responsive layouts, forms, typography, and native components such as tooltips and skeletons.

# Installed at

- `~/.claude/skills/modern-web-guidance/SKILL.md`
- `~/.agents/skills/modern-web-guidance/SKILL.md`
- `~/.gemini/config/skills/modern-web-guidance/SKILL.md`

# Trust notes

Markdown guides. The upstream search and retrieval workflow uses the companion npm CLI on demand. Use generic web-platform queries. The upstream trigger covers a wide range of frontend work. The catalog routes it to compatibility and native web platform questions.

License Apache-2.0. Verified the complete installed skill folder against the upstream revision below.

# Install or update

```bash
npx -y skills@1.5.18 add GoogleChrome/modern-web-guidance --skill modern-web-guidance -g -a claude-code gemini-cli codex -y --copy
ln -s ~/.claude/skills/modern-web-guidance ~/.gemini/config/skills/modern-web-guidance  # First install on Antigravity
```

# Upstream revision

Version 1.0.5 adds star-rating controls and non-rectangular CSS shapes. It revises streaming HTML, WebMCP tool registration, passkeys and post-quantum Web Crypto guidance. The update changes Markdown guides only. [Verified source at `f86bda7`](https://github.com/GoogleChrome/modern-web-guidance/blob/f86bda736bdb4cf7391e097b74adb0c2c8b700d0/skills/modern-web-guidance/SKILL.md).

# Sources

- [Upstream SKILL.md](https://github.com/GoogleChrome/modern-web-guidance/blob/f86bda736bdb4cf7391e097b74adb0c2c8b700d0/skills/modern-web-guidance/SKILL.md)
- [Routing playbook](/playbooks/agent-selection.md)
