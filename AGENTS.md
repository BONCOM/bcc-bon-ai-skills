---
type: Playbook
title: Using the Boncom skill inventory
description: Find a skill for the current client and verify its availability.
tags: [routing, catalog]
timestamp: 2026-12-13T19:44:35-07:00
---

# Choose a skill

Use a direct tool for a simple lookup. For a broader task, follow [agent selection](playbooks/agent-selection.md).

1. Filter [catalog.json](catalog.json) by client and task. Each entry has a unique name, category, description, client list, repository-relative page path and upstream resource.
2. Read the closest matching page. Confirm the skill is available in the current session and use its installed instructions. Catalog entries describe a recorded installation.
3. If nothing fits, check [deferred decisions](deferred/index.md) before recommending an addition. Follow the [trust review](playbooks/install-and-update.md) before installing or updating anything.

For example, find Codex skills that mention diagrams from the repository root.

```sh
jq -r '.[] | select(.available_in | index("Codex")) | select(.description | test("diagram"; "i")) | .path' catalog.json
```

When editing the catalog, update the [Markdown indexes](index.md) and [regenerate the JSON](README.md#maintenance). Keep source revisions, trust notes and installation details in the individual skill pages.
