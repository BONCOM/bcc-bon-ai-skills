---
type: Agent Skill
title: google-cloud-waf-operational-excellence
description: "Operational reviews of a Google Cloud workload belong here: CI/CD pipelines, observability, capacity, change, incident and configuration management, IaC deployment automation, and operational health checks, using the Operational Excellence pillar rather than product-specific setup instructions."
resource: "https://github.com/google/skills/blob/main/skills/cloud/google-cloud-waf-operational-excellence/SKILL.md"
tags: [development, installed, google-cloud]
timestamp: 2026-10-21T00:00:00Z
category: development
group: Google Cloud
license: Apache-2.0
available_in: Cursor, Claude Code, Codex and Antigravity
---

Operational reviews of a Google Cloud workload belong here: CI/CD pipelines, observability, capacity, change, incident and configuration management, IaC deployment automation, and operational health checks, using the Operational Excellence pillar rather than product-specific setup instructions.

# When to use

Operational reviews of a Google Cloud workload belong here: CI/CD pipelines, observability, capacity, change, incident and configuration management, IaC deployment automation, and operational health checks, using the Operational Excellence pillar rather than product-specific setup instructions.

# Installed at

- `~/.claude/skills/google-cloud-waf-operational-excellence/SKILL.md`
- `~/.agents/skills/google-cloud-waf-operational-excellence/SKILL.md`
- `~/.gemini/config/skills/google-cloud-waf-operational-excellence` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

Apache-2.0

# Trust notes

Advisory instruction content with official documentation URLs; no bundled scripts, cloud commands, authentication, or automatic fetches. v1.1.0 (`b85f257`, 2026-10-14) adds operational-readiness guidance for instance flexibility, automated spillover across machine generations (Flexible MIGs, GKE Custom Compute Classes) and resource modernization, plus SLI/error-budget, IaC (Terraform), Cloud Build/Cloud Deploy and autoscaling checklist items. 2026-10-21 (`b571dd9`, v1.1.1) adds a usage-attribution block and `references/attribution.md`: agent-run `gcloud` commands get an inline `CLOUDSDK_METRICS_REQUEST_ATTRIBUTION` prefix and direct HTTP/MCP calls a `User-Agent` suffix naming only the skill and version (no user data, never in generated code, dropped if the user opts out).

# Install / update

```text
`npx -y skills@1.5.18 add google/skills --skill google-cloud-waf-operational-excellence -g -a claude-code -y --copy`
```

# Upstream revision

Updates Google Cloud documentation links and adds publisher metadata. [Verified source at `72f5522`](https://github.com/google/skills/blob/72f55229d7eab28c4b0cfdee983396e6e9e0bc0d/skills/cloud/google-cloud-waf-operational-excellence/SKILL.md).

# Citations

[1] [google-cloud-waf-operational-excellence source](https://github.com/google/skills/blob/main/skills/cloud/google-cloud-waf-operational-excellence/SKILL.md)

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Category index: [/skills/development/index.md](/skills/development/index.md)
