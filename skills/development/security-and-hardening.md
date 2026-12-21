---
type: Agent Skill
title: security-and-hardening
description: "Security-sensitive code belongs under this skill when it accepts untrusted input, handles authentication or sessions, stores private data, or calls an external service. The workflow starts with trust boundaries and a short threat model, then applies concrete controls for validation, authorization, s"
resource: "https://github.com/addyosmani/agent-skills/blob/45fa0dce6a1db104b1f6ad9b1616f73f012c9362/skills/security-and-hardening/SKILL.md"
tags: [development, installed, development-quality]
timestamp: 2026-11-14T00:00:00Z
category: development
group: Development quality
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
---

Security-sensitive code belongs under this skill when it accepts untrusted input, handles authentication or sessions, stores private data, or calls an external service. The workflow starts with trust boundaries and a short threat model, then applies concrete controls for validation, authorization, secrets, uploads, webhooks, and data handling.

# When to use

Security-sensitive code belongs under this skill when it accepts untrusted input, handles authentication or sessions, stores private data, or calls an external service. The workflow starts with trust boundaries and a short threat model, then applies concrete controls for validation, authorization, secrets, uploads, webhooks, and data handling.

# Installed at

- `~/.claude/skills/security-and-hardening/SKILL.md`
- `~/.agents/skills/security-and-hardening/SKILL.md`
- `~/.gemini/config/skills/security-and-hardening` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

MIT

# Trust notes

Instruction-only; no bundled executable scripts. Its examples mention package-manager audits and external security services, but the package does not call them automatically. Fixed a broken relative link to `references/` (was resolving one directory too shallow). Adds a new "Data Privacy & Compliance" section distinguishing security ("can an attacker read it") from privacy ("should we hold it at all") and widens the trigger description to cover GDPR/CCPA-relevant work. 2026-10-03 (`229e576`): the zod example in `references/hardening-patterns.md` now checks the title minimum after trimming, so a whitespace-only title is rejected. 2026-10-31 (`d051d88`, `78f00a4`, `30187c1` 2026-10-29): the description names session cookies, the staged-secret scan prints only file names (`git diff --cached -i -G... --name-only`) so credentials never reach tool logs, and the validation example returns a 404 for a missing task. 2026-11-14 (`58433eb` 2026-11-12, `c512fe8` 2026-11-13, merged `7acb450`): OWASP Top 10 references renumbered to the 2025 edition (Insecure Design is A06:2025, supply chain A03:2025), and the session example fails at startup when `SESSION_SECRET` is missing instead of running with an undefined secret.

# Install / update

```text
`npx -y skills@1.5.18 add addyosmani/agent-skills --skill security-and-hardening -g -a claude-code -y --copy`
```

# Upstream revision

Adds request field allowlists, proxy-aware Express rate limiting, and canonical allowed roots for safe deletion. [Verified source at `45fa0dc`](https://github.com/addyosmani/agent-skills/blob/45fa0dce6a1db104b1f6ad9b1616f73f012c9362/skills/security-and-hardening/SKILL.md).

# Citations

[1] [security-and-hardening source](https://github.com/addyosmani/agent-skills/blob/45fa0dce6a1db104b1f6ad9b1616f73f012c9362/skills/security-and-hardening/SKILL.md)

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Category index: [/skills/development/index.md](/skills/development/index.md)
