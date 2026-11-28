---
id: start
title: Start here
description: Connect an AI provider and make your first reversible rendering change.
section: Get started
order: 0
revision: 4
kind: guide
previous:
next: install
---

## Overview {#overview}

CyRSAssistant is a Windows x64 ReShade add-on. Describe a look, inspect real effect names and values, tune a preset, generate a new FX or replace an identified game pixel shader. A separate companion connects the game to your provider.

Start with [installation](doc:install), [find the panels](doc:tour), then [connect a provider](doc:connect). In [Chat](doc:chat), ask for an inspection before requesting a small change. Review it in the game and save the preset only when satisfied. The Previous / Next links below follow this first-session path.

```diagram
{"type": "flow", "title": "Your first session", "nodes": [{"id": "node-0", "label": "Install the ZIP", "x": 20, "y": 20, "width": 570}, {"id": "node-1", "label": "Connect a provider", "x": 20, "y": 120, "width": 570}, {"id": "node-2", "label": "Describe or inspect", "x": 20, "y": 220, "width": 570}, {"id": "node-3", "label": "Review the result", "x": 20, "y": 320, "width": 570}, {"id": "node-4", "label": "Save or restore", "x": 20, "y": 420, "width": 570}], "edges": [{"from": "node-0", "to": "node-1"}, {"from": "node-1", "to": "node-2"}, {"from": "node-2", "to": "node-3"}, {"from": "node-3", "to": "node-4"}], "description": "Follow a first session from installation to a reviewed change. Save a preset only after checking the image."}
```

```callout
{"type": "info", "title": "Note", "body": "Help works while disconnected and with no loaded effects. It opens the packaged CyDoc reader in your default browser through file://. Reading never calls a provider or changes rendering."}
```

English is the default. Options > Language > Français switches the interface immediately and selects French for the next manual launch. The reader also offers an English / Français selector while keeping page and section IDs.

## Choose your task {#choose-task}

- **Adjust an installed effect** — [Inspect and tune](doc:effects). Read actual values, make one small edit and try Undo.
- **Add a post-process** — [Generate a new FX](doc:create). A separate FX with named controls; judge its appearance in the game.
- **Replace an existing effect** — [Replace an FX](doc:replace-fx). Identify a unique filename and keep the tracked restoration available.
- **Work on a game pixel shader** — [Native shaders](doc:native-shaders). Inspect captured DX11/DX12 bytecode and identify the target first.
- **Use an external agent or script** — [MCP](doc:mcp) or [CLI](doc:cli). Choose the transport and its access settings independently of chat.
- **Resolve a failure** — [Troubleshooting](doc:troubleshooting). Start from the visible symptom and verify recovery.

## Related topics {#related}

- [Installation and requirements](doc:install)
- [Connect a provider](doc:connect)
- [Chat, history and useful requests](doc:chat)
- [Troubleshooting](doc:troubleshooting)
