---
id: permissions
title: Permissions and approvals
description: Choose automatic actions, individual approvals or multiple rendering operations.
section: Get started
order: 5
revision: 6
parent: chat
kind: guide
previous: chat
next: effects
---

## Overview {#overview}

The modes below govern the integrated assistant and controlled HTTP MCP profiles. HTTP **Free** and **Token only** allow all exposed operations without additional action confirmation, independently of the chat mode. **Local controlled** and **Protected** retain these application approvals. [Choose the HTTP access profile](doc:sdk#local-access).

The native SDK CLI and stdio MCP additionally require `--allow-write` for writes. This does not bypass Ask mode. Noninteractive CLI calls fail rather than approve themselves; supervised callers can use `--wait-for-approval`. The model cannot change the permission mode or resolve its own approval.

| Mode | Behavior |
| --- | --- |
| Automatic (default) | Reads and requested edits without extra approval. One rendering operation per message. |
| Ask each time | Names and values directly readable. Each rendering edit and source/disassembly transmission needs approval. |
| Full access to ReShade tools | Reads and multiple rendering operations without intermediate approval. |

Select Options > Permission mode. The choice is saved per game. Changing mode cancels a pending request and invalidates its approvals, without restoring earlier edits.

```diagram
{"type": "flow", "title": "Ask each time", "nodes": [{"id": "node-0", "label": "Assistant proposes", "x": 20, "y": 20, "width": 250}, {"id": "node-1", "label": "Inspect values or source", "x": 20, "y": 120, "width": 250}, {"id": "node-2", "label": "Allow this action?", "x": 20, "y": 220, "width": 250, "kind": "decision"}, {"id": "node-3", "label": "Apply approved action", "x": 20, "y": 440, "width": 250}, {"id": "node-4", "label": "Verify result", "x": 20, "y": 550, "width": 250}, {"id": "denied", "label": "Stop this action", "x": 350, "y": 250, "width": 250}], "edges": [{"from": "node-0", "to": "node-1"}, {"from": "node-1", "to": "node-2"}, {"from": "node-2", "to": "node-3", "label": "Allow"}, {"from": "node-3", "to": "node-4"}, {"from": "node-2", "to": "denied", "label": "Deny"}], "description": "In Ask each time mode, only an allowed action proceeds. A denial stops that pending action without undoing earlier edits."}
```

Approval belongs to one action, request and exact payload. A changed action needs another approval. Denying or cancelling interrupts the pending action. Review source-transmission summaries before approving.

```callout
{"type": "info", "title": "Note", "body": "Full access covers the add-on’s tools. It does not grant a terminal, arbitrary files or permissions in another AI app. Stdio MCP writing is separately controlled by --allow-write."}
```

## Related topics {#related}

- [Chat, history and useful requests](doc:chat)
- [History, storage and provider data](doc:history-privacy)
- [External MCP clients](doc:mcp)
