---
id: connect
title: Connecter un fournisseur
description: Choisissez une session CLI ou une API et comprenez l’état de connexion.
section: Prise en main
order: 3
sourceRevision: 6
parent: start
kind: guide
previous: tour
next: chat
---

## Vue d’ensemble {#overview}

CyRSAssistant utilise les conversations CyMCPSDK. Le sélecteur propose aussi OpenCode ACP, Antigravity, OpenAI Responses, Anthropic Messages, Ollama et LM Studio. Les identifiants de modèles proviennent du fournisseur lorsqu’il les expose ; déconnectez/modifiez pour les changer. Un CLI installé ne prouve pas l’accès au compte ou au modèle. Voir [l’intégration SDK](doc:sdk).

| Fournisseur | Prérequis |
| --- | --- |
| Codex (session CLI) | CLI installé et connexion valide. Modèle vide utilise son défaut. |
| Claude Code (session CLI) | CLI installé et connexion valide. Modèle vide utilise son défaut. |
| API compatible OpenAI | Base API ou URL Chat Completions complète, modèle et clé si nécessaire. |
| Modèle local (API) | Serveur local compatible lancé et identifiant réel du modèle. |
| OpenCode ACP | CLI OpenCode compatible, compte et modèle configurés. |
| Antigravity | Agent natif compatible installé et son compte. |
| OpenAI Responses | Base API Responses, identifiant réel du modèle et clé. |
| Anthropic Messages | Base API Messages, identifiant réel du modèle et clé. |
| Ollama | Service Ollama lancé et modèle déjà installé. |
| LM Studio | Serveur LM Studio lancé et modèle déjà chargé. |

```steps
{"items": [{"title": "Choisir un fournisseur", "body": "Utilisez Déconnecter / modifier avant de changer des réglages actifs. Sélectionnez un fournisseur dont vous avez déjà une session CLI ou un serveur API/local.", "result": "Connexion affiche les champs d’URL, de modèle ou de session correspondants.", "troubleshooting": "Consultez les prérequis ci-dessus ; Modèle local n’installe ni ne lance un modèle."}, {"title": "Renseigner ses réglages", "body": "Pour Chat Completions, utilisez la base API ou l’URL complète existante. Les autres adaptateurs utilisent leur base API. Indiquez le modèle réel et une clé dans Clé API seulement si nécessaire ; jamais dans le tchat.", "result": "Les réglages correspondent au service et à l’adaptateur choisis.", "troubleshooting": "Voir les [erreurs d’API et de modèle](doc:troubleshooting#connection). Les services distants exigent HTTPS."}, {"title": "Connecter la session", "body": "Cliquez sur Connecter. Le compagnon démarre automatiquement et tente la découverte des modèles lorsque le fournisseur la permet.", "result": "L’état signale une session initialisée ou une erreur précise. Cela ne prouve pas l’accès à l’inférence.", "troubleshooting": "Si le compagnon est inaccessible, vérifiez son emplacement et reconnectez-le selon le [dépannage de connexion](doc:troubleshooting#connection)."}, {"title": "Vérifier une première réponse", "body": "Ouvrez Tchat et envoyez une petite demande d’inspection du [tutoriel de première conversation](doc:chat#overview).", "result": "Le fournisseur répond ; tout problème de modèle, de session ou de quota apparaît sur cette demande réelle.", "troubleshooting": "Une session CLI reconnue ne prouve pas l’accès au modèle. Vérifiez le compte et le modèle hors du jeu."}]}
```

```image
{"id": "connection-preview", "src": "assets/screenshots/connection-preview.png", "alt": "Capture de développement antérieure en français : choix du fournisseur et session locale Codex reconnue. L’interface actuelle utilise Connexion.", "controls": "minimal"}
```

Capture de développement antérieure en français : choix du fournisseur et session locale Codex reconnue. L’interface actuelle utilise Connexion.

```text
URL : http://127.0.0.1:1234/v1/chat/completions
Modèle : identifiant indiqué par votre serveur
Clé API : uniquement si le serveur en exige une
```

Les serveurs distants exigent HTTPS ; HTTP est accepté uniquement sur localhost. Le serveur doit implémenter l’adaptateur choisi : Chat Completions, Responses, Messages, Ollama ou LM Studio. Modèle local n’installe ni ne lance un modèle.

```callout
{"type": "info", "title": "Note", "body": "Connecter initialise la session SDK et tente la découverte des modèles lorsqu’elle est disponible. Aucun message payant n’est envoyé pour tester l’inférence. Le message suivant vérifie l’accès réel au modèle ; contrôlez URL, session, modèle et quota."}
```

## À lire aussi {#related}

- [Dépannage](doc:troubleshooting)
- [Historique, stockage et données fournisseur](doc:history-privacy)
- [Clients MCP externes](doc:mcp)
