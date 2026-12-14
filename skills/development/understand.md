---
type: Agent Skill
title: understand
description: "Map a codebase into a searchable knowledge graph and explore its structure in a local dashboard."
resource: "https://github.com/Egonex-AI/Understand-Anything/blob/main/understand-anything-plugin/skills/understand/SKILL.md"
tags: [development, installed]
timestamp: 2026-12-14T02:42:20Z
category: development
group: Workflow and discovery
license: MIT
available_in: Cursor, Claude Code, Codex and Antigravity
---

Map a codebase into a searchable knowledge graph and explore its structure in a local dashboard.

# When to use

Use `understand` to build or refresh a repository map, then use the dashboard or explanation commands to explore it.

# Installed at

- `~/.agents/skills/understand/SKILL.md` for Codex and Cursor.
- `~/.claude/skills/understand/SKILL.md` for Claude Code.
- `~/.gemini/config/skills/understand/SKILL.md` for Antigravity.

# Trust notes

The shared checkout contains the Node and Python helpers, analyzers, and dashboard. The skill links resolve into that workspace so they can find the built core. Installing the skill links invokes no repository analysis.

# Install and update

The bundle also installs `understand-chat`, `understand-dashboard`, `understand-diff`, `understand-domain`, `understand-explain`, `understand-figma`, `understand-knowledge`, and `understand-onboard`. For an update, fast-forward the existing checkout after reviewing upstream changes, then rerun dependency installation and the core build. Use Node.js 22 or newer and Corepack.

```bash
git clone https://github.com/Egonex-AI/Understand-Anything.git ~/.understand-anything/repo
plugin_dir="$HOME/.understand-anything/repo/understand-anything-plugin"
corepack pnpm --dir "$plugin_dir" install --frozen-lockfile
corepack pnpm --dir "$plugin_dir" --filter @understand-anything/core build
mkdir -p ~/.agents/skills ~/.claude/skills ~/.gemini/config/skills
for skill_dir in "$plugin_dir"/skills/*; do
  test -f "$skill_dir/SKILL.md" || continue
  for app_dir in ~/.agents/skills ~/.claude/skills ~/.gemini/config/skills; do
    target="$app_dir/${skill_dir##*/}"
    if [ ! -e "$target" ] && [ ! -L "$target" ]; then
      ln -s "$skill_dir" "$target"
    fi
  done
done
```

# Sources

[Verified upstream revision](https://github.com/Egonex-AI/Understand-Anything/blob/0d4ee57b5a517e674684ed7a14e027924878b1c2/understand-anything-plugin/skills/understand/SKILL.md)
