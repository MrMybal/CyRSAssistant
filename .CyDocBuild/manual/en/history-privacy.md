---
id: history-privacy
title: History, storage and provider data
description: Know what is stored locally and which data reaches the selected provider.
section: Get started
order: 15
revision: 6
parent: permissions
kind: guide
previous: permissions
next:
---

## Overview {#overview}

The overlay and SDK retain full in-memory history; polling exposes the latest 32 messages. Optional private checkpoints can restore a session and its transcript. API context projection is separately configurable and preserves full stored history and complete tool exchanges. Native agents retain native context. See [retention and options](doc:sdk#options).

| Data | Lifetime / location |
| --- | --- |
| Conversation | Full in-memory conversation per runtime; optional private SDK checkpoints. Polling returns the latest 32 messages. |
| Provider context | SDK conversation history, optionally projected by the API context window. Provider switches seed up to 16 prior messages / 24,000 characters. |
| Settings | Provider, endpoint, model, language and permissions in ReShade.ini. |
| API key | Memory for the session; enter again after restart. |
| Catalog | CyRSAssistant/library: metadata and requested descriptions. |
| Replacement archive | CyRSAssistant/replacements: proposed HLSL and metadata, without replay. |
| Generated FX / preset | Configured shader folders / active preset, written by corresponding operations. |

Switching providers keeps local recent history, which may accompany the next request to the newly selected provider. New conversation clears local context; it does not erase provider records or restore rendering.

```diagram
{"type": "flow", "title": "Request data path", "nodes": [{"id": "node-0", "label": "Your message and recent context", "x": 20, "y": 20, "width": 210}, {"id": "node-1", "label": "Relevant effect names and values", "x": 250, "y": 20, "width": 210}, {"id": "node-2", "label": "Authorized source/disassembly if needed", "x": 480, "y": 20, "width": 210}, {"id": "node-3", "label": "Selected provider", "x": 250, "y": 180, "width": 210}, {"id": "node-4", "label": "Validated response and tools", "x": 250, "y": 300, "width": 210}], "edges": [{"from": "node-0", "to": "node-3"}, {"from": "node-1", "to": "node-3"}, {"from": "node-2", "to": "node-3", "dashed": true}, {"from": "node-3", "to": "node-4"}], "description": "Message context and relevant effect metadata reach the selected provider. Source or disassembly is included only when requested through authorized tools."}
```

Source-reading permissions matter because code/disassembly can be transmitted. Integrated chat does not automatically see screenshots. External MCP clients independently decide what they send to models.

```callout
{"type": "info", "title": "Note", "body": "Provider retention, billing and account access belong to the provider. Do not type secrets in chat. Copy puts transcript contents on the clipboard; review before sharing. This manual itself is local and needs no companion or network. CyDoc can keep reader bookmarks and private notes in browser storage, depending on the file-origin policy; use its export controls for a separate copy."}
```

## Related topics {#related}

- [Chat, history and useful requests](doc:chat)
- [Permissions and approvals](doc:permissions)
- [Updates, backups and rollback](doc:update)
