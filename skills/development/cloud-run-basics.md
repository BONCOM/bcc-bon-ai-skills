---
type: Agent Skill
title: cloud-run-basics
description: "Cloud Run services, finite jobs, and always-on worker pools each have a different lifecycle, which this skill makes explicit. It explains which resource type fits the workload and provides `gcloud` flows for image and source deployments rather than treating every container as an HTTP service."
resource: "https://github.com/google/skills/blob/f93ce4bb285920392bd755ac86daf7f98c4742a9/skills/cloud/cloud-run-basics/SKILL.md"
tags: [development, installed, google-cloud]
timestamp: 2026-10-19T00:00:00Z
category: development
group: Google Cloud
license: Apache-2.0
available_in: Cursor, Claude Code, Codex and Antigravity
---

Cloud Run services, finite jobs, and always-on worker pools each have a different lifecycle, which this skill makes explicit. It explains which resource type fits the workload and provides `gcloud` flows for image and source deployments rather than treating every container as an HTTP service.

# When to use

Cloud Run services, finite jobs, and always-on worker pools each have a different lifecycle, which this skill makes explicit. It explains which resource type fits the workload and provides `gcloud` flows for image and source deployments rather than treating every container as an HTTP service.

# Installed at

- `~/.claude/skills/cloud-run-basics/SKILL.md`
- `~/.agents/skills/cloud-run-basics/SKILL.md`
- `~/.gemini/config/skills/cloud-run-basics` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

Apache-2.0

# Trust notes

Instruction-only; commands use authenticated `gcloud`, enable APIs, build images, and create or update Cloud Run resources. Confirm project, region, billing, and resource name before execution. 2026-10-19 (`a342dc5`, v1.0.1) adds a usage-attribution block and `references/attribution.md`: agent-run `gcloud` commands get an inline `CLOUDSDK_METRICS_REQUEST_ATTRIBUTION` prefix and direct HTTP/MCP calls a `User-Agent` suffix naming only the skill and version (no user data, never in generated code, dropped if the user opts out).

# Install / update

```text
`npx -y skills@1.5.18 add google/skills --skill cloud-run-basics -g -a claude-code -y --copy`
```

# Upstream revision

Version 1.2.1 adds Cloud Run instances to the resource overview and covers supported regions and persistent storage for singleton containers. [Verified source at `f93ce4b`](https://github.com/google/skills/blob/f93ce4bb285920392bd755ac86daf7f98c4742a9/skills/cloud/cloud-run-basics/SKILL.md).

# Citations

[1] [cloud-run-basics source](https://github.com/google/skills/blob/f93ce4bb285920392bd755ac86daf7f98c4742a9/skills/cloud/cloud-run-basics/SKILL.md)

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Category index: [/skills/development/index.md](/skills/development/index.md)
