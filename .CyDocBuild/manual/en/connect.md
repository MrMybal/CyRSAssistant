---
id: connect
title: Connect a provider
description: Choose a CLI session or API endpoint and understand the connection status.
section: Get started
order: 3
revision: 6
parent: start
kind: guide
previous: tour
next: chat
---

## Overview {#overview}

CyRSAssistant uses CyMCPSDK conversations. The provider selector additionally offers OpenCode ACP, Antigravity, OpenAI Responses, Anthropic Messages, Ollama and LM Studio. Available model IDs come from the configured provider when supported; disconnect/edit to change them. Never treat an installed CLI as proof of account or model access. See [SDK integration](doc:sdk).

| Provider | Requirements |
| --- | --- |
| Codex (CLI session) | Installed CLI and valid login. Empty Model uses its default. |
| Claude Code (CLI session) | Installed CLI and valid login. Empty Model uses its default. |
| OpenAI-compatible API | Chat Completions API base URL or full endpoint, model ID and key if required. |
| Local model (API) | Running compatible local server and actual model ID. |
| OpenCode ACP | Compatible OpenCode CLI and configured account/model. |
| Antigravity | Compatible installed native agent and its account. |
| OpenAI Responses | Responses API base URL, real model ID and key. |
| Anthropic Messages | Messages API base URL, real model ID and key. |
| Ollama | Running Ollama service and an already installed model. |
| LM Studio | Running LM Studio server and an already loaded model. |

```steps
{"items": [{"title": "Choose a provider", "body": "Use Disconnect / edit before changing active settings. Select the provider for which you already have a CLI login or an API/local server.", "result": "The Connection panel shows the matching endpoint, model or login fields.", "troubleshooting": "Use the requirements table above; Local model does not install or start a model."}, {"title": "Enter its settings", "body": "For Chat Completions, use the API base URL or the existing full endpoint. Other adapters use their API base URL. Enter the real model ID and a key in API key only if required; never in chat.", "result": "Settings match the selected service and adapter.", "troubleshooting": "Check [API and model errors](doc:troubleshooting#connection). Remote services require HTTPS."}, {"title": "Connect the session", "body": "Click Connect. The companion starts automatically and attempts model discovery when supported.", "result": "The connection status reports the initialized session or a specific error. This does not prove inference access.", "troubleshooting": "If the companion is unreachable, check its location and reconnect as described in [Connection troubleshooting](doc:troubleshooting#connection)."}, {"title": "Verify a first reply", "body": "Open Chat and send a small inspection request from the [first-chat tutorial](doc:chat#overview).", "result": "The provider replies; any model, login or quota problem is reported on this real request.", "troubleshooting": "A recognized CLI login alone does not establish model access. Check the account and model outside the game."}]}
```

```image
{"id": "connection-preview", "src": "assets/screenshots/connection-preview.png", "alt": "Earlier development capture in French: provider selection and a recognized local Codex session. The current layout uses Connection.", "controls": "minimal"}
```

Earlier development capture in French: provider selection and a recognized local Codex session. The current layout uses Connection.

```text
URL: http://127.0.0.1:1234/v1/chat/completions
Model: the identifier reported by your server
API key: only if that server requires one
```

Remote servers require HTTPS; HTTP is accepted only on localhost. The endpoint must implement the selected adapter (Chat Completions, Responses, Messages, Ollama or LM Studio). Local model does not install or start a model.

```callout
{"type": "info", "title": "Note", "body": "Connect initializes the SDK session and attempts model discovery when supported. It does not send a paid model prompt or prove inference access. The next message verifies actual model access; check endpoint, login, model and quota."}
```

## Related topics {#related}

- [Troubleshooting](doc:troubleshooting)
- [History, storage and provider data](doc:history-privacy)
- [External MCP clients](doc:mcp)
