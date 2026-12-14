---
type: Agent Skill
title: google-cloud-waf-security
description: "Security-pillar reviews of Google Cloud workloads are its job. The skill turns workload details into requirements and recommendations for identity, network boundaries, data protection, threat defense, privacy, and operations."
resource: "https://github.com/google/skills/blob/main/skills/cloud/google-cloud-waf-security/SKILL.md"
tags: [development, installed, google-cloud]
timestamp: 2026-11-12T00:00:00Z
category: development
group: Google Cloud
license: Apache-2.0
available_in: Cursor, Claude Code, Codex and Antigravity
---

Security-pillar reviews of Google Cloud workloads are its job. The skill turns workload details into requirements and recommendations for identity, network boundaries, data protection, threat defense, privacy, and operations.

# When to use

Security-pillar reviews of Google Cloud workloads are its job. The skill turns workload details into requirements and recommendations for identity, network boundaries, data protection, threat defense, privacy, and operations.

# Installed at

- `~/.claude/skills/google-cloud-waf-security/SKILL.md`
- `~/.agents/skills/google-cloud-waf-security/SKILL.md`
- `~/.gemini/config/skills/google-cloud-waf-security` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

Apache-2.0

# Trust notes

Advisory instruction content with official documentation URLs; no bundled scripts, cloud commands, authentication, or automatic fetches. Now adds an explicit 5-step workflow (context → gap analysis → recommendations → explanation → iteration), a shared-responsibility/shared-fate principle, and Cloud Identity/BigQuery-log-export coverage in the product list. 2026-10-21 (`b571dd9`, v1.0.1) adds a usage-attribution block and `references/attribution.md`: agent-run `gcloud` commands get an inline `CLOUDSDK_METRICS_REQUEST_ATTRIBUTION` prefix and direct HTTP/MCP calls a `User-Agent` suffix naming only the skill and version (no user data, never in generated code, dropped if the user opts out). 2026-11-12 (`4c6800d`, v1.0.2): renamed to the Security, Privacy, and Compliance pillar; the description now lists triggers (firewall rules, zero trust, audit logging, SAIF, data residency, sovereignty) and excludes the other WAF pillars, and the core principles are rewritten with concrete controls (CMEK/CSEK, VPC Service Controls, Defender's Advantage). Still advisory only.

# Install / update

```text
`npx -y skills@1.5.18 add google/skills --skill google-cloud-waf-security -g -a claude-code -y --copy`
```

# Upstream revision

Adds Google publisher metadata and refreshes the skill version. [Verified source at `72f5522`](https://github.com/google/skills/blob/72f55229d7eab28c4b0cfdee983396e6e9e0bc0d/skills/cloud/google-cloud-waf-security/SKILL.md).

# Citations

[1] [google-cloud-waf-security source](https://github.com/google/skills/blob/main/skills/cloud/google-cloud-waf-security/SKILL.md)

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Category index: [/skills/development/index.md](/skills/development/index.md)
