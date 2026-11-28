---
id: tour
title: Find your way around
description: Find Chat, Connection, Effects, Shaders, Options and contextual help.
section: Get started
order: 2
revision: 5
parent: start
kind: guide
previous: install
next: connect
---

## Overview {#overview}

| Area | Purpose |
| --- | --- |
| Header | Provider status and permission mode. |
| Chat | Conversation, progress, cancellation and approvals. |
| Options | Language, assistant permission mode and optional HTTP MCP with its access profile. |
| Connection | Provider, model, endpoint, session-only key and connection. |
| Effects | Scan/reload, techniques, values, undo, presets and generated FX. |
| Shaders | Native hashes, inspection and restoration. |
| Help | Offline manual, search, illustrations and diagrams. |

Provider readiness is not a measure of effect quality. Check the effect status separately. Collapsing Techniques or Parameters hides rows without disabling effects.

Use Open documentation in Help, or a contextual Help button beside the tools. CyDoc opens the exact page in the default browser; no WebView, local server or reader installation is required.

Press F1 while a CyRSAssistant tab has focus to open its contextual help. Use browser zoom to adjust reading size. CyDoc preserves reading positions, code tabs and navigation during the reader session. Ctrl+K opens search; F1 returns to Start here. Image enlargement stays inside the reader and Escape reduces it.


[Language, search filters, reading mode and personal notes](doc:localization#reader).

```diagram
{"type": "flow", "title": "Which workflow?", "nodes": [{"id": "choose", "label": "Choose your task", "x": 20, "y": 220, "width": 210}, {"id": "node-0", "label": "Ask: Chat", "x": 380, "y": 20, "width": 250, "link": "doc:chat"}, {"id": "node-1", "label": "Provider: Connection", "x": 380, "y": 130, "width": 250, "link": "doc:connect"}, {"id": "node-2", "label": "Tune: Effects", "x": 380, "y": 240, "width": 250, "link": "doc:effects"}, {"id": "node-3", "label": "Native code: Shaders", "x": 380, "y": 350, "width": 250, "link": "doc:native-shaders"}, {"id": "node-4", "label": "Explanation: Help", "x": 380, "y": 460, "width": 250, "link": "doc:localization#reader"}], "edges": [{"from": "choose", "to": "node-0"}, {"from": "choose", "to": "node-1"}, {"from": "choose", "to": "node-2"}, {"from": "choose", "to": "node-3"}, {"from": "choose", "to": "node-4"}], "description": "Choose an independent branch for your task. Each linked panel name opens the corresponding guide; this is not a required sequence."}
```

## Related topics {#related}

- [Connect a provider](doc:connect)
- [Inspect and tune installed effects](doc:effects)
- [Inspect and replace game shaders](doc:native-shaders)
