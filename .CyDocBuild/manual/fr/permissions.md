---
id: permissions
title: Autorisations et validations
description: Choisissez les actions automatiques, les validations ou les opérations multiples.
section: Prise en main
order: 5
sourceRevision: 6
parent: chat
kind: guide
previous: chat
next: effects
---

## Vue d’ensemble {#overview}

Les modes ci-dessous gouvernent l’assistant intégré et les profils HTTP contrôlés. **Free** et **Jeton seul** autorisent toutes les opérations exposées sans confirmation supplémentaire, indépendamment du mode du tchat. **Local contrôlé** et **Protégé** conservent ces validations applicatives. [Choisir le profil HTTP](doc:sdk#local-access).

Le CLI SDK natif et MCP stdio exigent aussi `--allow-write` pour écrire. Cela ne contourne pas À la demande. Les appels CLI non interactifs échouent sans s’autoriser eux-mêmes ; un appel supervisé peut utiliser `--wait-for-approval`. Le modèle ne peut ni changer ce mode ni valider sa propre action.

| Mode | Comportement |
| --- | --- |
| Automatique (par défaut) | Lectures et modifications demandées sans validation supplémentaire. Une opération de rendu par message. |
| À la demande | Noms et valeurs directement lisibles. Chaque modification et transmission de source/désassemblage doit être autorisée. |
| Accès complet aux outils ReShade | Lectures et plusieurs opérations de rendu sans validation intermédiaire. |

Choisissez Options > Mode d’autorisation. Le choix est mémorisé par jeu. Changer de mode annule la demande en cours et invalide ses autorisations sans restaurer les modifications précédentes.

```diagram
{"type": "flow", "title": "À la demande", "nodes": [{"id": "node-0", "label": "L’assistant propose", "x": 20, "y": 20, "width": 250}, {"id": "node-1", "label": "Examiner valeurs ou sources", "x": 20, "y": 120, "width": 250}, {"id": "node-2", "label": "Autoriser cette action ?", "x": 20, "y": 220, "width": 250, "kind": "decision"}, {"id": "node-3", "label": "Appliquer l’action approuvée", "x": 20, "y": 440, "width": 250}, {"id": "node-4", "label": "Vérifier le résultat", "x": 20, "y": 550, "width": 250}, {"id": "denied", "label": "Arrêter cette action", "x": 350, "y": 250, "width": 250}], "edges": [{"from": "node-0", "to": "node-1"}, {"from": "node-1", "to": "node-2"}, {"from": "node-2", "to": "node-3", "label": "Autoriser"}, {"from": "node-3", "to": "node-4"}, {"from": "node-2", "to": "denied", "label": "Refuser"}], "description": "En mode À la demande, seule une action autorisée se poursuit. Un refus arrête cette action sans annuler les modifications précédentes."}
```

L’autorisation concerne une action, une demande et son contenu exact. Une action modifiée doit être approuvée à nouveau. Refuser ou annuler interrompt l’action en attente. Lisez le résumé d’envoi des sources avant d’autoriser.

```callout
{"type": "info", "title": "Note", "body": "L’accès complet concerne les outils de l’add-on. Il ne donne ni terminal, ni fichiers arbitraires, ni permissions d’une autre application IA. L’écriture MCP stdio reste contrôlée par --allow-write."}
```

## À lire aussi {#related}

- [Tchat, historique et demandes utiles](doc:chat)
- [Historique, stockage et données fournisseur](doc:history-privacy)
- [Clients MCP externes](doc:mcp)
