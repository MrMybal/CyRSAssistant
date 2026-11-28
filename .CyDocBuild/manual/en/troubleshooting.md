---
id: troubleshooting
title: Troubleshooting
description: Resolve connection, compilation, missing controls and documentation problems.
section: Help and reference
order: 16
revision: 5
kind: guide
previous: update
next: reference
---

## Overview {#overview}

Start with the symptom below. Check the visible state before retrying an edit: a timeout or cancellation can leave earlier changes active.

## Add-on or local manual missing {#installation}

```details
{"title": "CyRSAssistant is absent", "body": "**Check:** Windows x64, ReShade with full add-on support, actual rendering executable folder and Add-ons / Log.\n\n**Recovery:** Close the game and re-extract the matching install ZIP beside its ReShade DLL; see [installation](doc:install).\n\n**Expected result:** The CyRSAssistant panel appears in ReShade."}
```

```details
{"title": "Help cannot open, or the manual is blank", "body": "**Check:** Documentation.html and the complete DocData folder are together in CyRSAssistant/Documentation. JavaScript is enabled in the browser.\n\n**Recovery:** Restore the complete Documentation folder from the ZIP and reopen Documentation.html. Keep its scripts, styles and assets together.\n\n**Expected result:** Start here appears locally without a provider or server."}
```

## Chat, model or connection unavailable {#connection}

```details
{"title": "Send is disabled", "body": "**Check:** Provider connected, nonblank text and no request already running.\n\n**Recovery:** Connect, enter a message, then wait for or cancel the active request.\n\n**Expected result:** Send becomes available and one request starts."}
```

```details
{"title": "CLI session recognized but no reply", "body": "**Check:** The first message checks actual model access; login detection is not inference.\n\n**Recovery:** Verify the CLI account, model and quota outside the game, then reconnect.\n\n**Expected result:** A small chat request receives a model reply."}
```

```details
{"title": "API connection fails", "body": "**Check:** Selected adapter, API base URL or full Chat Completions endpoint, actual model ID, required key and running server.\n\n**Recovery:** Correct settings through Disconnect / edit. Use HTTPS remotely; HTTP is accepted only on loopback. See [provider setup](doc:connect).\n\n**Expected result:** The session initializes and a real message succeeds."}
```

```details
{"title": "Companion is unreachable", "body": "**Check:** CyRSAssistantCompanion.exe is beside the add-on. A missing heartbeat is reported after ten seconds.\n\n**Recovery:** Disconnect and reconnect after restoring matching package files.\n\n**Expected result:** Connection reports the service again."}
```

```details
{"title": "External MCP client is refused", "body": "**Check:** HTTP is enabled and uses the copied address and access profile; token profiles also need the copied token. Stdio writes need --allow-write.\n\n**Recovery:** Match the chosen [transport and access settings](doc:mcp); controlled profiles may require approval in the game.\n\n**Expected result:** A read-only call returns state; allowed writes follow that transport’s controls."}
```

## Effects or generated FX do not behave as expected {#effects}

```details
{"title": "No editable values", "body": "**Check:** Loaded FX, compilation errors and ReShade performance mode.\n\n**Recovery:** Reload effects after installing files; resolve compiler errors and leave performance mode if editable values are needed.\n\n**Expected result:** Effects shows editable controls for a successfully loaded FX. Chat remains usable without them."}
```

```details
{"title": "Source is ambiguous", "body": "**Check:** Duplicate filenames in overlapping search roots.\n\n**Recovery:** Resolve duplicates or identify a unique loaded FX before requesting an edit.\n\n**Expected result:** The inspection names one exact target."}
```

```details
{"title": "Generated effect fails", "body": "**Check:** Final generated-effect status and the specific ReShade Log/compiler error.\n\n**Recovery:** Correct that error or request a simpler supported effect; see [generation limits](doc:create).\n\n**Expected result:** Final status identifies a compiled, initialized effect; then verify the picture."}
```

```details
{"title": "The old bloom remains", "body": "**Check:** Did you request an addition or a replacement? Which filename and techniques are active?\n\n**Recovery:** Use the exact target in a [replacement request](doc:replace-fx), or disable the unwanted technique explicitly.\n\n**Expected result:** Only the intended combination of effects remains active."}
```

```details
{"title": "Undo is unavailable", "body": "**Check:** A later edit, scan or reload can invalidate the single snapshot.\n\n**Recovery:** Read current values; use a preset backup if a tracked undo is no longer possible.\n\n**Expected result:** Known settings are restored without applying a stale patch."}
```

## Native shader or DX12 replacement refused {#native-shaders}

```details
{"title": "Shader hash not found", "body": "**Check:** Was the relevant scene rendered after startup? A game update can change bytecode and hashes.\n\n**Recovery:** Render the scene, refresh the captured inventory and inspect the current hash.\n\n**Expected result:** The target is captured and identified through actual rendering analysis."}
```

```details
{"title": "DX12 replacement is refused", "body": "**Check:** Contract/pipeline error and complete CyRSAssistantRuntime with DXC and validator.\n\n**Recovery:** Restore missing matching runtime files. If the contract is unsupported, keep or restore the original; see [DX12 limits](doc:dx12-hud).\n\n**Expected result:** A compatible replacement is armed, or the original remains active with a clear limitation."}
```

## Timeout or unclear result {#timeouts}

Keep the game presenting frames, read current state and inspect the scene before retrying. Restore an unsuitable replacement using its matching restore command. Success means the displayed state and scene agree; a successful compilation alone is insufficient.

For a reproducible report, record the action, visible status, exact FX filename or shader hash, graphics API and relevant Log/compiler lines. Remove credentials, personal paths and private chat details before sharing.

## Related topics {#related}

- [Connect a provider](doc:connect)
- [Inspect and tune installed effects](doc:effects)
- [Inspect and replace game shaders](doc:native-shaders)
- [Limits and technical reference](doc:reference)
