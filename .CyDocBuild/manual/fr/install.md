---
id: install
title: Installation et prérequis
description: Placez l’add-on, le compagnon, DXC et le manuel près de l’exécutable de rendu.
section: Prise en main
order: 1
sourceRevision: 5
parent: start
kind: guide
previous: start
next: tour
---

## Vue d’ensemble {#overview}

Les binaires natifs nécessitent aussi le runtime Microsoft Visual C++ 2015–2022 x64. Le CLI natif fourni utilise les mêmes outils que le tchat ; ses options avancées figurent dans [les options SDK](doc:sdk#options).

Utilisez un jeu Windows 64 bits et ReShade 6.8 avec support complet des add-ons. L’intégration cible l’API 20 et le pont ImGui 1.92.5. Le remplacement natif concerne les pixel shaders Direct3D 11/12, pas toutes les API graphiques.

```steps
{"items": [{"title": "Préparer le dossier du jeu", "body": "Fermez le jeu. Sauvegardez une installation existante et repérez la DLL ReShade de l’exécutable de rendu, par exemple dxgi.dll ou d3d11.dll.", "result": "Vous avez identifié le véritable dossier de rendu et conservé une sauvegarde.", "troubleshooting": "Un lanceur peut utiliser un autre dossier. Vérifiez où ReShade se charge."}, {"title": "Extraire le ZIP d’installation", "body": "Extrayez le ZIP Windows x64 complet dans ce dossier, en gardant tous les sous-dossiers. Le ZIP de développement a une autre arborescence.", "result": "L’add-on, le compagnon, le CLI, le runtime et CyRSAssistant/Documentation correspondent à l’arborescence ci-dessous.", "troubleshooting": "Rétablissez les dossiers complets ; voir [l’add-on ou les fichiers manquants](doc:troubleshooting#installation)."}, {"title": "Vérifier le panneau et l’aide", "body": "Lancez le jeu, ouvrez ReShade (Home par défaut), vérifiez Add-ons / Log puis ouvrez CyRSAssistant. Dans Aide, choisissez Ouvrir la documentation.", "result": "Le panneau apparaît et le manuel local s’ouvre avant même la connexion à un fournisseur.", "troubleshooting": "Consultez les [vérifications d’installation et d’aide](doc:troubleshooting#installation), puis passez à [Connexion](doc:connect)."}]}
```

```text
Dossier du jeu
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

Python est intégré au compagnon. L’overlay ne demande ni Python séparé ni terminal. Installez le CLI du fournisseur natif choisi et ouvrez sa session séparément. Les profils API ou locaux utilisent un serveur existant ; ils n’installent pas de modèles. Les réglages avancés facultatifs utilisent un sdk-options.json séparé, décrit dans [les options SDK](doc:sdk#options).

```callout
{"type": "info", "title": "Note", "body": "Gardez CyRSAssistantRuntime à côté de l’add-on pour DXC, ainsi que Documentation et LICENCES. L’add-on n’installe ni packs de shaders, ni CLI fournisseur, ni poids de modèles."}
```

## À lire aussi {#related}

- [Mises à jour, sauvegardes et retour arrière](doc:update)
- [Connecter un fournisseur](doc:connect)
- [Dépannage](doc:troubleshooting)
