---
id: create
title: Generate a new ReShade FX
description: Describe a new FX and request named controls for strength, threshold or color.
section: Rendering / ReShade effects
order: 7
revision: 4
parent: effects
kind: guide
previous: effects
next: replace-fx
---

## Overview {#overview}

**Goal:** add a separate post-process with named controls. **Before starting:** connect a provider, keep your preset backup and note the scene you will use for comparison.

Ask explicitly for an addition when you want a new post-process. The assistant generates a constrained standalone FX, precompiles it, writes a new content-addressed CyRS_<name>_<hash>.fx in a configured effect folder, reloads ReShade and checks activation.

```text
Add an anamorphic bloom with intensity, threshold, soft knee and horizontal spread controls. Keep existing effects enabled and provide useful control ranges.
```

```diagram
{"type": "flow", "title": "Generation lifecycle", "nodes": [{"id": "node-0", "label": "Describe an addition", "x": 20, "y": 20, "width": 570}, {"id": "node-1", "label": "Generate and precompile", "x": 20, "y": 120, "width": 570}, {"id": "node-2", "label": "Write a new FX", "x": 20, "y": 220, "width": 570}, {"id": "node-3", "label": "Reload and initialize", "x": 20, "y": 320, "width": 570}, {"id": "node-4", "label": "Read values and verify activation", "x": 20, "y": 420, "width": 570}], "edges": [{"from": "node-0", "to": "node-1"}, {"from": "node-1", "to": "node-2"}, {"from": "node-2", "to": "node-3"}, {"from": "node-3", "to": "node-4"}], "description": "A new FX is written separately, then reloaded and initialized. Check the final status before judging the visual result."}
```

Up to 16 named float controls are supported. The body uses authorized screen/color sampling, time and pixel-size helpers. Unrestricted includes, declarations and loops are not accepted. Some requests exceed the generator’s capabilities.

```steps
{"items": [{"title": "Wait for the final status", "body": "After sending an explicit addition request, wait through precompilation, file writing, reload and initialization.", "result": "The final status reports a generated filename and activation, or a specific failure.", "troubleshooting": "Use the final status and ReShade Log to [resolve generation errors](doc:troubleshooting#effects). Do not repeat a pending request."}, {"title": "Inspect the generated controls", "body": "Find the reported filename in Effects or ReShade Home and read its named parameters.", "result": "The new FX and its controls are identifiable separately from your existing effects.", "troubleshooting": "Reload and inspect errors if the reported FX is not available."}, {"title": "Judge the image and keep or disable it", "body": "Compare the scene and performance. Use Disable last generated effect if unsuitable; its source stays on disk. Save preset explicitly to preserve chosen activation and settings.", "result": "You have verified the visual result and either kept or disabled the addition. Compilation alone does not establish quality.", "troubleshooting": "Cancel does not delete files or restore changes already applied; inspect the current effect state first."}]}
```

```callout
{"type": "info", "title": "Note", "body": "Generation reloads effects and may briefly interrupt rendering. After an error/cancellation, inspect Effects and Log before retrying. Cancel does not delete files or restore edits already applied."}
```

## Related topics {#related}

- [Replace an existing FX](doc:replace-fx)
- [Inspect and tune installed effects](doc:effects)
- [Troubleshooting](doc:troubleshooting)
