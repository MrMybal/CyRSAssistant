---
id: history-privacy
title: Historique, stockage et données fournisseur
description: Comprenez les données locales et celles transmises au fournisseur choisi.
section: Prise en main
order: 15
sourceRevision: 6
parent: permissions
kind: guide
previous: permissions
next:
---

## Vue d’ensemble {#overview}

Actuellement, le panneau et le SDK conservent tout l’historique en mémoire ; le suivi expose les 32 derniers messages. Des checkpoints privés facultatifs restaurent une session et son contenu. La projection du contexte API est réglable séparément et préserve l’historique intégral et les échanges d’outils complets. Les agents natifs conservent leur contexte natif. Voir [la conservation et les options](doc:sdk#options).

| Donnée | Durée / emplacement |
| --- | --- |
| Conversation | Conversation intégrale en mémoire ; checkpoints SDK privés facultatifs. Le suivi expose les 32 derniers messages. |
| Contexte fournisseur | Historique SDK, projeté si une fenêtre de contexte API est configurée. Un changement de fournisseur reprend jusqu’à 16 messages précédents / 24 000 caractères. |
| Réglages | Fournisseur, URL, modèle, langue et autorisations dans ReShade.ini. |
| Clé API | Mémoire de la session ; à ressaisir au redémarrage. |
| Catalogue | CyRSAssistant/library : métadonnées et descriptions demandées. |
| Archive de remplacement | CyRSAssistant/replacements : HLSL proposé et métadonnées, sans rejeu. |
| FX générés / preset | Dossiers de shaders configurés / preset actif, écrits par les opérations correspondantes. |

Changer de fournisseur conserve les échanges récents locaux, qui peuvent accompagner la demande suivante au nouveau fournisseur. Nouvelle conversation efface ce contexte local, sans supprimer les traces fournisseur ni restaurer le rendu.

```diagram
{"type": "flow", "title": "Parcours des données", "nodes": [{"id": "node-0", "label": "Message et contexte récent", "x": 20, "y": 20, "width": 210}, {"id": "node-1", "label": "Noms et valeurs utiles", "x": 250, "y": 20, "width": 210}, {"id": "node-2", "label": "Source/désassemblage autorisé si nécessaire", "x": 480, "y": 20, "width": 210}, {"id": "node-3", "label": "Fournisseur choisi", "x": 250, "y": 180, "width": 210}, {"id": "node-4", "label": "Réponse et outils validés", "x": 250, "y": 300, "width": 210}], "edges": [{"from": "node-0", "to": "node-3"}, {"from": "node-1", "to": "node-3"}, {"from": "node-2", "to": "node-3", "dashed": true}, {"from": "node-3", "to": "node-4"}], "description": "Le contexte des messages et les métadonnées pertinentes des effets atteignent le fournisseur choisi. Source ou désassemblage sont inclus seulement via les outils autorisés si nécessaire."}
```

Les autorisations de lecture importent car le code/désassemblage peut être transmis. Le tchat intégré ne voit pas automatiquement les captures. Les clients MCP externes décident séparément de leurs envois aux modèles.

```callout
{"type": "info", "title": "Note", "body": "Conservation, facturation et accès au compte relèvent du fournisseur. Ne saisissez pas de secrets dans le tchat. Copier place les échanges dans le presse-papiers : relisez avant partage. Le manuel lui-même est local et ne demande ni compagnon ni réseau. CyDoc peut conserver favoris et notes privées dans le stockage du navigateur selon sa politique file:// ; utilisez ses contrôles d’export pour en garder une copie."}
```

## À lire aussi {#related}

- [Tchat, historique et demandes utiles](doc:chat)
- [Autorisations et validations](doc:permissions)
- [Mises à jour, sauvegardes et retour arrière](doc:update)
