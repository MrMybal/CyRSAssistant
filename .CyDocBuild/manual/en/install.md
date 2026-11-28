---
id: install
title: Installation and requirements
description: Place the add-on, companion, DXC runtime and manual beside the rendering executable.
section: Get started
order: 1
revision: 5
parent: start
kind: guide
previous: start
next: tour
---

## Overview {#overview}

Use a 64-bit Windows game, ReShade 6.8 with full add-on support and the Microsoft Visual C++ 2015–2022 x64 runtime. The integration targets API 20 and the ImGui 1.92.5 bridge. Native game-shader replacement supports Direct3D 11/12 pixel shaders, not every graphics API.

```steps
{"items": [{"title": "Prepare the game folder", "body": "Close the game. Back up an existing installation and locate the ReShade DLL used by the rendering executable, for example dxgi.dll or d3d11.dll.", "result": "You have the actual rendering folder and a backup.", "troubleshooting": "A launcher may use a different folder. Check where ReShade itself loads."}, {"title": "Extract the install ZIP", "body": "Extract the complete Windows x64 install ZIP there, keeping all subfolders. The developer ZIP has a different layout.", "result": "The add-on, companion, CLI, runtime and CyRSAssistant/Documentation match the layout below.", "troubleshooting": "Restore the complete folder tree; see [missing add-on or files](doc:troubleshooting#installation)."}, {"title": "Check the panel and help", "body": "Start the game, open ReShade (Home by default), check Add-ons / Log and open CyRSAssistant. In Help, choose Open documentation.", "result": "The panel is visible and the local manual opens even before connecting a provider.", "troubleshooting": "Check the [installation and help checks](doc:troubleshooting#installation), then continue with [Connection](doc:connect)."}]}
```

```text
Game folder
  CyRSAssistant.addon64
  CyRSAssistantCompanion.exe
  CyRSAssistantCLI.exe
  CyRSAssistantRuntime/
    dxcompiler.dll
    dxil.dll
    LICENSE-LLVM.txt
    LICENSE-MS.txt
  CyRSAssistant/
    INSTALL.txt
    sdk-options.example.json
    Documentation/
      Documentation.html
      DocAI.md
      DocData/
        assets/
  LICENCES/
```

Python is bundled in the companion. Normal overlay use needs neither a separate Python installation nor a terminal. Install and sign in to the selected native provider separately. API/local profiles use an existing server; they do not install models. Optional advanced settings use a separate sdk-options.json, described in [SDK options](doc:sdk#options).

```callout
{"type": "info", "title": "Note", "body": "Keep CyRSAssistantRuntime next to the add-on for DXC, and retain Documentation and LICENCES. The add-on does not install shader packs, provider CLIs or model weights."}
```

## Related topics {#related}

- [Updates, backups and rollback](doc:update)
- [Connect a provider](doc:connect)
- [Troubleshooting](doc:troubleshooting)
