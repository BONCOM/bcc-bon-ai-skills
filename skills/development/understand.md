---
type: Agent Skill
title: understand
description: "Map a codebase into a searchable knowledge graph and explore its structure in a local dashboard."
resource: "https://github.com/KnowifyLab/Understand-Anything/blob/de4f1c1d7c726d721026dc7bbdd189a8e2d4fa2f/understand-anything-plugin/skills/understand/SKILL.md"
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

- `~/.agents/skills/understand/SKILL.md` for Codex.
- `~/.claude/skills/understand/SKILL.md` for Claude Code and Cursor.
- `~/.gemini/config/skills/understand/SKILL.md` for Antigravity.

# Trust notes

The shared checkout contains the Node and Python helpers, analyzers, and dashboard. The skill links resolve into that workspace so they can find the built core. The standalone skill can check GitHub release metadata when invoked. The separate cloud publishing skill requires its own review.

# Install and update

The bundle also installs `understand-chat`, `understand-dashboard`, `understand-diff`, `understand-domain`, `understand-explain`, `understand-figma`, `understand-knowledge`, and `understand-onboard`. For an update, fast-forward the existing checkout after reviewing upstream changes, then use the repository root lockfile to reinstall dependencies and rebuild the core, skill runtime, and dashboard. Use Node.js 22 or newer and Corepack.

```bash
git clone https://github.com/KnowifyLab/Understand-Anything.git ~/.understand-anything/repo
plugin_dir="$HOME/.understand-anything/repo/understand-anything-plugin"
(cd "$plugin_dir/.." &&
  corepack pnpm install --frozen-lockfile &&
  corepack pnpm --filter @understand-anything/core build &&
  corepack pnpm --filter @understand-anything/skill build &&
  corepack pnpm --filter @understand-anything/dashboard build)
mkdir -p ~/.agents/skills ~/.claude/skills ~/.gemini/config/skills
for name in understand understand-chat understand-dashboard understand-diff understand-domain understand-explain understand-figma understand-knowledge understand-onboard; do
  skill_dir="$plugin_dir/skills/$name"
  test -f "$skill_dir/SKILL.md" || continue
  for app_dir in ~/.agents/skills ~/.claude/skills ~/.gemini/config/skills; do
    target="$app_dir/${skill_dir##*/}"
    if [ ! -e "$target" ] && [ ! -L "$target" ]; then
      ln -s "$skill_dir" "$target"
    fi
  done
done
```

# Upstream revision

Version 2.10.7 adds a shared local graph query command, prepares batches with reusable workers, and improves parser coverage and incremental relationship recovery. The current dashboard adds team notes when Understand Anything Cloud enables them. The local dashboard was rebuilt from the pinned lockfile. [Verified source at `de4f1c1`](https://github.com/KnowifyLab/Understand-Anything/blob/de4f1c1d7c726d721026dc7bbdd189a8e2d4fa2f/understand-anything-plugin/skills/understand/SKILL.md).

# Sources

[Installed source at `de4f1c1`](https://github.com/KnowifyLab/Understand-Anything/blob/de4f1c1d7c726d721026dc7bbdd189a8e2d4fa2f/understand-anything-plugin/skills/understand/SKILL.md)

[Repository transfer](https://github.com/KnowifyLab/Understand-Anything/commit/9de7fe23a3dd1a4ddd645f7f0d654cefb9004cd9)
