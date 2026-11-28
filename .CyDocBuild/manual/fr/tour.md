---
id: tour
title: Se repérer dans l’interface
description: Repérez Tchat, Connexion, Effets, Shaders, Options et l’aide contextuelle.
section: Prise en main
order: 2
sourceRevision: 5
parent: start
kind: guide
previous: install
next: connect
---

## Vue d’ensemble {#overview}

| Zone | Rôle |
| --- | --- |
| En-tête | État fournisseur et autorisations. |
| Tchat | Conversation, progression, annulation et validations. |
| Options | Langue, mode d’autorisation de l’assistant et MCP HTTP facultatif avec son profil d’accès. |
| Connexion | Fournisseur, modèle, URL, clé de session et connexion. |
| Effets | Scan/rechargement, techniques, valeurs, annulation, presets et FX générés. |
| Shaders | Empreintes natives, inspection et restauration. |
| Aide | Manuel hors ligne, recherche, illustrations et schémas. |

L’état prêt du fournisseur ne mesure pas la qualité d’un effet. Vérifiez séparément l’état de l’effet. Replier Techniques ou Paramètres masque les lignes sans désactiver les effets.

Utilisez Ouvrir la documentation dans Aide ou un bouton contextuel à côté des outils. CyDoc ouvre la bonne page dans le navigateur par défaut, sans WebView, serveur local ni installation de lecteur.

Appuyez sur F1 lorsque l’onglet CyRSAssistant a le focus pour ouvrir son aide contextuelle. Utilisez le zoom du navigateur pour la taille de lecture. CyDoc conserve positions, onglets de code et navigation pendant la session. Ctrl+K ouvre la recherche ; F1 revient à Commencer ici. L’agrandissement des images reste dans le lecteur ; Échap le réduit.


[Langue, filtres de recherche, mode lecture et notes personnelles](doc:localization#reader).

```diagram
{"type": "flow", "title": "Quel parcours ?", "nodes": [{"id": "choose", "label": "Choisir une tâche", "x": 20, "y": 220, "width": 210}, {"id": "node-0", "label": "Question : Tchat", "x": 380, "y": 20, "width": 250, "link": "doc:chat"}, {"id": "node-1", "label": "Fournisseur : Connexion", "x": 380, "y": 130, "width": 250, "link": "doc:connect"}, {"id": "node-2", "label": "Réglage : Effets", "x": 380, "y": 240, "width": 250, "link": "doc:effects"}, {"id": "node-3", "label": "Code natif : Shaders", "x": 380, "y": 350, "width": 250, "link": "doc:native-shaders"}, {"id": "node-4", "label": "Explication : Aide", "x": 380, "y": 460, "width": 250, "link": "doc:localization#reader"}], "edges": [{"from": "choose", "to": "node-0"}, {"from": "choose", "to": "node-1"}, {"from": "choose", "to": "node-2"}, {"from": "choose", "to": "node-3"}, {"from": "choose", "to": "node-4"}], "description": "Choisissez une branche indépendante selon votre tâche. Chaque nom de panneau ouvre son guide ; ce n’est pas une suite imposée."}
```

## À lire aussi {#related}

- [Connecter un fournisseur](doc:connect)
- [Inspecter et régler les effets installés](doc:effects)
- [Inspecter et remplacer les shaders du jeu](doc:native-shaders)
