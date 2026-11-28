---
id: chat
title: Chat, history and useful requests
description: Send requests, refine a look, cancel work and manage conversation context.
section: Get started
order: 4
revision: 6
parent: start
kind: guide
previous: connect
next: permissions
---

## Overview {#overview}

The chat displays SDK text deltas as they arrive. Cancel interrupts the provider and rejects subsequent stale actions; previous edits remain active. The optional attachment field accepts an explicitly selected local file, loaded on the worker and sent only when the provider supports it. Full in-memory chat is retained; [private session persistence](doc:sdk#options) is optional.

**Goal:** inspect installed effects and make one small, reversible adjustment. **Before starting:** connect a provider and load an editable FX if you want a rendering change. Ordinary conversation also works with no loaded effect.

```steps
{"items": [{"title": "Inspect before changing anything", "body": "Connect a provider, open Chat and send the first example below. Enter adds a line; Ctrl+Enter or Send submits. No selected native shader is needed.", "result": "The reply identifies installed FX and actual parameter values without changing rendering. If none are loaded, it can explain that.", "troubleshooting": "If Send is disabled or no reply arrives, use [chat and connection checks](doc:troubleshooting#connection)."}, {"title": "Request one small change", "body": "Use an exact FX filename from the inspection and describe one visible change, such as the warmer-colors example below. If an approval appears, review the action and choose Allow this action or Deny this action.", "result": "Text appears progressively and the final reply reports the action or explains why it could not run.", "troubleshooting": "Resolve ambiguous filenames or missing controls with [effect checks](doc:troubleshooting#effects)."}, {"title": "Compare, undo and save deliberately", "body": "Look at the scene and the changed values in Effects. Refine the request or use Undo last edit while its snapshot is valid. Save preset explicitly when satisfied.", "result": "You can explain which value changed and whether you kept or undid it. Saving preserves the chosen preset settings.", "troubleshooting": "Cancel stops later actions; it does not undo earlier edits. Read current state before retrying a timeout."}]}
```

```image
{"id": "chat-preview", "src": "assets/screenshots/chat-preview.png", "alt": "Earlier v0.4.0 capture: chat history and an FX-generation example. Data access and controls have evolved since this capture.", "controls": "minimal"}
```

Earlier v0.4.0 capture: chat history and an FX-generation example. Data access and controls have evolved since this capture.

```text
List the installed bloom FX and read their parameter names, values and ranges. Do not change anything yet.
```

```text
Make colors slightly warmer while keeping current exposure. Use installed effects and report the values changed.
```

The assistant can page through names, values, bounds, descriptions and permitted FX/FXH sources or native inspection. Exact filenames reduce ambiguity. A hash identifies game bytecode, not its visual purpose.

New conversation clears local history and the draft, without undoing rendering. Copy conversation copies the transcript; messages also have Copy. One request runs at a time. Cancel request stops later actions; already applied changes remain active.

## Related topics {#related}

- [Permissions and approvals](doc:permissions)
- [Inspect and tune installed effects](doc:effects)
- [History, storage and provider data](doc:history-privacy)
