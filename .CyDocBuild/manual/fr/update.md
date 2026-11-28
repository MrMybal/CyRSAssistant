---
id: update
title: Mises à jour, sauvegardes et retour arrière
description: Mettez à jour en conservant presets, réglages, catalogues et shaders générés.
section: Aide et référence
order: 17
sourceRevision: 5
kind: guide
previous:
next: troubleshooting
---

## Vue d’ensemble {#overview}

Conservez aussi votre fichier CyRSAssistant/sdk-options.json et les dossiers privés d’historique ou de résultats que vous avez configurés. Le paquet fournit uniquement sdk-options.example.json et ne remplace pas vos réglages.

1. Fermez le jeu avant de remplacer les binaires. Sauvegardez ensemble add-on, compagnon, runtime et notices.
2. Préservez séparément ReShade.ini, presets, FX générés, CyRSAssistant/library et replacements.
3. Extrayez le ZIP au même emplacement en fusionnant les dossiers. Gardez Documentation et LICENCES. Ne supprimez pas CyRSAssistant existant : il peut contenir vos données.
4. Lancez et vérifiez version, langue, autorisations, fournisseur et effets. Ressaisissez les clés limitées à la session.
5. Pour revenir en arrière, fermez le jeu et restaurez l’ensemble cohérent binaires/runtime/notices. Gardez les configurations utilisateur sauf restauration explicite de leurs copies.

Aucun système de mise à jour automatique n’est fourni. Gardez le ZIP d’installation et le ZIP de développement/sources correspondant. Ne mélangez pas les binaires de versions différentes. Manuel et traductions sont construits pour la même version.

```callout
{"type": "info", "title": "Note", "body": "Fermer le jeu termine les conversations en RAM et les remplacements natifs temporaires. Sauvegarder un preset et conserver les FX générés ne rend pas un remplacement natif persistant. Ce parcours ne supprime pas les sauvegardes."}
```

## À lire aussi {#related}

- [Installation et prérequis](doc:install)
- [Historique, stockage et données fournisseur](doc:history-privacy)
- [Licences et sources](doc:licensing)
