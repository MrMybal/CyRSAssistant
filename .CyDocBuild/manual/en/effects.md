---
id: effects
title: Inspect and tune installed effects
description: Read real effect values, edit techniques, undo changes and save a preset.
section: Rendering / ReShade effects
order: 6
revision: 4
kind: guide
previous: permissions
next: create
---

## Overview {#overview}

**Goal:** learn one control without generating a new effect. **Before starting:** load a compiled FX with editable values in ReShade and keep a copy of your preset. This panel workflow needs no provider connection.

```steps
{"items": [{"title": "Find a loaded control", "body": "Open Effects, click Scan effects and use Filter. Expand Techniques or Parameters; read the filename, label, value and tooltip.", "result": "You have a unique loaded effect and an editable parameter.", "troubleshooting": "No rows? Check [compilation and performance mode](doc:troubleshooting#effects). Scan refreshes inventory; Load / reload effects recompiles files."}, {"title": "Try one bounded edit", "body": "Note the original value. Toggle a technique or edit one value; confirm numeric edits with Enter. Read-only runtime values cannot be edited here.", "result": "The displayed value updates and the scene reflects that control when its technique is active.", "troubleshooting": "A loaded but disabled technique may have no visible effect. Check its activation before making another edit."}, {"title": "Undo or keep the result", "body": "Compare the scene. Use Undo last edit while its single snapshot remains valid; otherwise keep the result and explicitly Save preset when satisfied.", "result": "Undo restores the tracked value, or the active preset is saved with your chosen settings.", "troubleshooting": "Manual edits, a new scan or a reload may invalidate Undo. Keep preset backups before larger changes."}]}
```

| Action | What it changes |
| --- | --- |
| Scan effects | Refreshes the loaded inventory and IDs; normally clears undo. |
| Load / reload effects | Asks ReShade to recompile FX on the next frame. |
| Undo last edit | Restores one tracked patch if values still match and the inventory remains valid. |
| Save preset | Writes the active preset through ReShade. |

Scan is not a compiler reload or download. After adding an FX to a configured search folder, reload effects. Performance mode or compilation errors may leave no editable values. Chat still works.

```callout
{"type": "info", "title": "Note", "body": "Undo has one in-memory step. Manual edits, refreshes or reloads may invalidate it. Technique order is not changed. There are no automatic historical preset backups; keep copies before substantial edits."}
```

## Related topics {#related}

- [Generate a new ReShade FX](doc:create)
- [Replace an existing FX](doc:replace-fx)
- [Troubleshooting](doc:troubleshooting)
