---
type: Agent Skill
title: gh
description: "GitHub operations via the gh CLI — PR inspection/review/merge, issues, CI checks, releases, workflow runs, code search, repo and label management. Does not commit, stage, push, or create PRs (retired the bundled commit and pr-stack skills)."
resource: "https://github.com/paulnsorensen/skillz-that-grillz/blob/02dcf3613f9871a8a4cb3f4ff3c466ff79e0b5f4/skills/gh/SKILL.md"
tags: [development, installed, github]
timestamp: 2026-07-21T00:00:00Z
category: development
group: Development quality
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
---

Day-to-day GitHub work through the `gh` CLI: PR inspection/review/merge, issues, CI/workflow status, releases, repo/label management, and code search. Uses `gh --jq` / `--template` and `--body-file` for PR/issue bodies. Treats local `git` as read-only (status/diff/log); does not stage, commit, push, or create PRs — the repo retired its bundled `commit` and `pr-stack` skills in favor of an external `/plate` workflow.

# When to use

Use when reviewing/merging PRs, checking CI, working issues/releases, or other `gh` tasks. Prefer existing Cursor commit/PR user rules (or `/plate`) for commits, pushes, and PR creation. Prefer Superpowers review skills for code-quality review.

# Installed at

- `~/.claude/skills/gh/SKILL.md`
- `~/.agents/skills/gh/SKILL.md`
- `~/.gemini/config/skills/gh` (symlink to the Claude Code copy, read by Antigravity)

# Availability

Cursor, Claude Code, Codex and Antigravity

# License

MIT

# Trust notes

**Retired upstream (2026-09-28, `b068dac`):** skillz-that-grillz now publishes only its `skillz` package; `gh` was retired ("use the `gh` CLI directly") and removed `skills/gh/`. The current default branch is `dist` and still omits the skill. The catalog keeps the historical copy for review. [Verified default-branch snapshot](https://github.com/paulnsorensen/skillz-that-grillz/tree/4c155e451fe5183822a484d9a203c25c8f7cfe3d).

Instruction plus `references/` (jq recipes, troubleshooting, automation, extras). No bundled installer scripts. Later use runs authenticated `gh` against GitHub and can create/merge PRs, edit issues, trigger workflows, and change repo settings — confirm destructive actions. Skills.sh: Gen Safe, Socket 0 alerts, Snyk Med Risk.

# Install / update

The catalog keeps the historical copy. [Last upstream snapshot](https://github.com/paulnsorensen/skillz-that-grillz/blob/02dcf3613f9871a8a4cb3f4ff3c466ff79e0b5f4/skills/gh/SKILL.md). [Retirement commit](https://github.com/paulnsorensen/skillz-that-grillz/commit/b068dacbae5b8afd8c3abe2f531adc5193a99e25).

# Related

- Routing: [/playbooks/agent-selection.md](/playbooks/agent-selection.md)
- Category index: [/skills/development/index.md](/skills/development/index.md)
- Boncom team grant on new repos: local Cursor rule / skill `boncom-new-repo-team-access`

# Citations

[1] [gh skill source](https://github.com/paulnsorensen/skillz-that-grillz/blob/02dcf3613f9871a8a4cb3f4ff3c466ff79e0b5f4/skills/gh/SKILL.md)
