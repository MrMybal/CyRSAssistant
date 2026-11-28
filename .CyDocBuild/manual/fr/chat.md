---
id: chat
title: Tchat, historique et demandes utiles
description: Envoyez une demande, affinez le rendu, annulez et gérez la conversation.
section: Prise en main
order: 4
sourceRevision: 6
parent: start
kind: guide
previous: connect
next: permissions
---

## Vue d’ensemble {#overview}

Le tchat affiche le texte SDK progressivement. Annuler interrompt le fournisseur et refuse les actions devenues obsolètes ; les modifications précédentes restent actives. Le champ de pièce jointe facultatif accepte un fichier local explicitement choisi, chargé sur le worker et envoyé seulement si le fournisseur le prend en charge. Le tchat intégral reste en mémoire ; la [conservation privée des sessions](doc:sdk#options) est facultative.

**Objectif :** inspecter les effets installés puis réaliser un petit réglage réversible. **Avant de commencer :** connectez un fournisseur et chargez un FX modifiable pour changer le rendu. Une conversation ordinaire fonctionne aussi sans effet chargé.

```steps
{"items": [{"title": "Inspecter avant de modifier", "body": "Connectez un fournisseur, ouvrez Tchat et envoyez le premier exemple ci-dessous. Entrée ajoute une ligne ; Ctrl+Entrée ou Envoyer transmet. Aucun shader natif sélectionné n’est nécessaire.", "result": "La réponse identifie les FX installés et les valeurs réelles sans modifier le rendu. Elle peut signaler qu’aucun effet n’est chargé.", "troubleshooting": "Si Envoyer est désactivé ou sans réponse, suivez les [vérifications du tchat et de la connexion](doc:troubleshooting#connection)."}, {"title": "Demander un petit réglage", "body": "Utilisez un nom de fichier FX exact issu de l’inspection et décrivez un changement visible, comme les couleurs plus chaudes de l’exemple ci-dessous. Si une validation apparaît, relisez l’action puis choisissez Autoriser cette action ou Refuser cette action.", "result": "Le texte apparaît progressivement et la réponse finale indique l’action effectuée ou la raison de son refus.", "troubleshooting": "Résolvez les fichiers ambigus ou les réglages absents avec les [vérifications des effets](doc:troubleshooting#effects)."}, {"title": "Comparer, annuler et enregistrer délibérément", "body": "Regardez la scène et les valeurs modifiées dans Effets. Affinez la demande ou utilisez Annuler la dernière modification tant que son état est valide. Enregistrez explicitement le preset une fois satisfait.", "result": "Vous pouvez identifier la valeur modifiée et préciser si vous l’avez gardée ou annulée. L’enregistrement conserve les réglages choisis du preset.", "troubleshooting": "Annuler la demande bloque les actions suivantes sans annuler les modifications précédentes. Relisez l’état courant avant de réessayer après un délai dépassé."}]}
```

```image
{"id": "chat-preview", "src": "assets/screenshots/chat-preview.png", "alt": "Capture antérieure v0.4.0 : historique et exemple de génération FX. L’accès aux données et les contrôles ont évolué depuis.", "controls": "minimal"}
```

Capture antérieure v0.4.0 : historique et exemple de génération FX. L’accès aux données et les contrôles ont évolué depuis.

```text
Liste les FX de bloom installés et lis les noms, valeurs et bornes de leurs paramètres. Ne modifie rien pour le moment.
```

```text
Réchauffe légèrement les couleurs en conservant l’exposition. Utilise les effets installés et indique les valeurs modifiées.
```

L’assistant peut parcourir noms, valeurs, bornes, descriptions et sources FX/FXH ou inspections natives autorisées. Un fichier exact réduit l’ambiguïté. Une empreinte identifie le bytecode du jeu, pas son rôle visuel.

Nouvelle conversation efface l’historique local et le brouillon sans annuler le rendu. Copier la conversation copie les échanges ; les messages possèdent aussi Copier. Une seule demande est active. Annuler bloque les actions ultérieures ; les changements déjà appliqués restent actifs.

## À lire aussi {#related}

- [Autorisations et validations](doc:permissions)
- [Inspecter et régler les effets installés](doc:effects)
- [Historique, stockage et données fournisseur](doc:history-privacy)
