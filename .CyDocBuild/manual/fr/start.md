---
id: start
title: Commencer ici
description: Connectez un fournisseur IA et réalisez un premier réglage réversible.
section: Prise en main
order: 0
sourceRevision: 4
kind: guide
previous:
next: install
---

## Vue d’ensemble {#overview}

CyRSAssistant est un add-on ReShade Windows x64. Décrivez un rendu, inspectez les noms et valeurs réels, réglez un preset, générez un FX ou remplacez un pixel shader identifié. Un compagnon séparé relie le jeu au fournisseur choisi.

Commencez par [installer](doc:install), [repérer les panneaux](doc:tour), puis [connecter un fournisseur](doc:connect). Dans [Tchat](doc:chat), demandez une inspection avant un petit réglage. Vérifiez-le dans le jeu et enregistrez le preset une fois satisfait. Les liens Précédent / Suivant ci-dessous suivent ce parcours de première session.

```diagram
{"type": "flow", "title": "Votre première session", "nodes": [{"id": "node-0", "label": "Installer le ZIP", "x": 20, "y": 20, "width": 570}, {"id": "node-1", "label": "Connecter un fournisseur", "x": 20, "y": 120, "width": 570}, {"id": "node-2", "label": "Décrire ou inspecter", "x": 20, "y": 220, "width": 570}, {"id": "node-3", "label": "Vérifier le résultat", "x": 20, "y": 320, "width": 570}, {"id": "node-4", "label": "Enregistrer ou restaurer", "x": 20, "y": 420, "width": 570}], "edges": [{"from": "node-0", "to": "node-1"}, {"from": "node-1", "to": "node-2"}, {"from": "node-2", "to": "node-3"}, {"from": "node-3", "to": "node-4"}], "description": "Suivez une première session de l’installation au réglage vérifié. Enregistrez le preset après avoir contrôlé l’image."}
```

```callout
{"type": "info", "title": "Note", "body": "L’aide fonctionne sans connexion et sans effet chargé. Elle ouvre le lecteur CyDoc fourni dans le navigateur via file://, sans requête fournisseur ni modification du rendu."}
```

L’anglais est la langue par défaut. Options > Language > Français change immédiatement l’interface et sélectionne le français au prochain lancement du manuel. Le lecteur CyDoc propose un sélecteur English / Français qui conserve page, section et média.

## Choisir une tâche {#choose-task}

- **Régler un effet installé** — [Inspecter et régler](doc:effects). Lire les valeurs réelles, modifier un réglage et essayer l’annulation.
- **Ajouter un post-traitement** — [Générer un FX](doc:create). Un FX séparé avec des réglages nommés ; jugez son rendu dans le jeu.
- **Remplacer un effet existant** — [Remplacer un FX](doc:replace-fx). Identifier un fichier unique et garder la restauration suivie disponible.
- **Modifier un pixel shader du jeu** — [Shaders natifs](doc:native-shaders). Inspecter le bytecode DX11/DX12 capturé et identifier d’abord la cible.
- **Utiliser un agent ou un script externe** — [MCP](doc:mcp) ou [CLI](doc:cli). Choisir le transport et ses accès indépendamment du tchat.
- **Résoudre un échec** — [Dépannage](doc:troubleshooting). Partir du symptôme visible et vérifier le rétablissement.

## À lire aussi {#related}

- [Installation et prérequis](doc:install)
- [Connecter un fournisseur](doc:connect)
- [Tchat, historique et demandes utiles](doc:chat)
- [Dépannage](doc:troubleshooting)
