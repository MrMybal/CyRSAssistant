---
id: create
title: Générer un nouvel effet ReShade FX
description: Décrivez un nouveau FX et demandez des contrôles d’intensité, de seuil ou de couleur.
section: Rendu / Effets ReShade
order: 7
sourceRevision: 4
parent: effects
kind: guide
previous: effects
next: replace-fx
---

## Vue d’ensemble {#overview}

**Objectif :** ajouter un post-traitement séparé avec des réglages nommés. **Avant de commencer :** connectez un fournisseur, gardez une copie du preset et repérez la scène de comparaison.

Demandez explicitement un ajout pour obtenir un nouvel effet. L’assistant génère un FX autonome contraint, le précompile, écrit un nouveau CyRS_<nom>_<empreinte>.fx identifié par son contenu dans un dossier configuré, recharge ReShade et vérifie l’activation.

```text
Ajoute un bloom anamorphique avec intensité, seuil, transition douce et étalement horizontal. Garde les effets existants actifs et propose des plages de réglage utiles.
```

```diagram
{"type": "flow", "title": "Cycle de génération", "nodes": [{"id": "node-0", "label": "Décrire un ajout", "x": 20, "y": 20, "width": 570}, {"id": "node-1", "label": "Générer et précompiler", "x": 20, "y": 120, "width": 570}, {"id": "node-2", "label": "Écrire un nouveau FX", "x": 20, "y": 220, "width": 570}, {"id": "node-3", "label": "Recharger et initialiser", "x": 20, "y": 320, "width": 570}, {"id": "node-4", "label": "Relire les valeurs et vérifier l’activation", "x": 20, "y": 420, "width": 570}], "edges": [{"from": "node-0", "to": "node-1"}, {"from": "node-1", "to": "node-2"}, {"from": "node-2", "to": "node-3"}, {"from": "node-3", "to": "node-4"}], "description": "Un nouveau FX est écrit séparément, puis rechargé et initialisé. Vérifiez l’état final avant de juger le rendu."}
```

Jusqu’à 16 contrôles float nommés sont pris en charge. Le corps utilise les fonctions autorisées d’échantillonnage écran/couleur, temps et taille de pixel. Includes, déclarations et boucles libres sont refusés. Certaines demandes dépassent ces capacités.

```steps
{"items": [{"title": "Attendre l’état final", "body": "Après une demande explicite d’ajout, attendez la précompilation, l’écriture, le rechargement et l’initialisation.", "result": "L’état final indique un fichier généré et son activation, ou un échec précis.", "troubleshooting": "Utilisez l’état final et ReShade Log pour [résoudre les erreurs de génération](doc:troubleshooting#effects). Ne répétez pas une demande encore active."}, {"title": "Inspecter les réglages générés", "body": "Repérez le fichier indiqué dans Effets ou ReShade Home et lisez ses paramètres nommés.", "result": "Le nouveau FX et ses réglages sont identifiables séparément des effets existants.", "troubleshooting": "Rechargez et examinez les erreurs si le FX indiqué n’est pas disponible."}, {"title": "Juger l’image et conserver ou désactiver", "body": "Comparez la scène et les performances. Utilisez Désactiver le dernier effet généré si le résultat ne convient pas ; sa source reste sur disque. Enregistrez explicitement le preset pour conserver l’activation et les réglages choisis.", "result": "Vous avez vérifié le rendu et conservé ou désactivé l’ajout. La compilation seule ne prouve pas sa qualité.", "troubleshooting": "Annuler ne supprime pas les fichiers et ne restaure pas les changements déjà appliqués ; inspectez d’abord l’état courant."}]}
```

```callout
{"type": "info", "title": "Note", "body": "La génération recharge les effets et peut interrompre brièvement le rendu. Après erreur/annulation, inspectez Effets et Log avant de réessayer. Annuler ne supprime pas les fichiers et ne restaure pas les changements déjà appliqués."}
```

## À lire aussi {#related}

- [Remplacer un effet FX existant](doc:replace-fx)
- [Inspecter et régler les effets installés](doc:effects)
- [Dépannage](doc:troubleshooting)
