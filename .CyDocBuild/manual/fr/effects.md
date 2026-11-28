---
id: effects
title: Inspecter et régler les effets installés
description: Lisez les valeurs réelles, réglez les techniques, annulez et sauvegardez un preset.
section: Rendu / Effets ReShade
order: 6
sourceRevision: 4
kind: guide
previous: permissions
next: create
---

## Vue d’ensemble {#overview}

**Objectif :** comprendre un réglage sans générer d’effet. **Avant de commencer :** chargez dans ReShade un FX compilé avec des valeurs modifiables et gardez une copie du preset. Ce parcours dans le panneau ne demande aucune connexion fournisseur.

```steps
{"items": [{"title": "Trouver un réglage chargé", "body": "Ouvrez Effets, cliquez sur Scanner les effets et utilisez Filtre. Dépliez Techniques ou Paramètres ; lisez le fichier, le libellé, la valeur et l’infobulle.", "result": "Vous avez un effet chargé sans ambiguïté et un paramètre modifiable.", "troubleshooting": "Aucune ligne ? Vérifiez [la compilation et le mode performance](doc:troubleshooting#effects). Scanner actualise l’inventaire ; Charger / recharger les effets recompile les fichiers."}, {"title": "Essayer un réglage borné", "body": "Notez la valeur d’origine. Activez une technique ou modifiez une valeur ; confirmez les nombres avec Entrée. Les valeurs pilotées par le runtime restent en lecture seule.", "result": "La valeur affichée change et la scène reflète ce réglage lorsque sa technique est active.", "troubleshooting": "Une technique chargée mais désactivée peut ne rien changer visuellement. Vérifiez son activation avant un autre réglage."}, {"title": "Annuler ou conserver le résultat", "body": "Comparez la scène. Utilisez Annuler la dernière modification tant que son unique état reste valide ; sinon conservez le résultat et Enregistrez le preset une fois satisfait.", "result": "L’annulation restaure la valeur suivie, ou le preset actif est enregistré avec les réglages choisis.", "troubleshooting": "Une modification manuelle, un nouveau scan ou un rechargement peut invalider l’annulation. Sauvegardez le preset avant de plus grands changements."}]}
```

| Action | Modification |
| --- | --- |
| Scanner les effets | Actualise l’inventaire chargé et les identifiants ; efface normalement l’annulation. |
| Charger / recharger les effets | Demande la recompilation des FX à la prochaine image. |
| Annuler la dernière modification | Restaure une modification suivie si les valeurs correspondent encore et l’inventaire reste valide. |
| Enregistrer le preset | Écrit le preset actif via ReShade. |

Le scan n’est ni un rechargement du compilateur ni un téléchargement. Après ajout d’un FX dans un dossier configuré, rechargez les effets. Le mode performance ou une erreur de compilation peut supprimer les valeurs modifiables. Le tchat reste disponible.

```callout
{"type": "info", "title": "Note", "body": "L’annulation possède une étape en mémoire. Modifications manuelles, scans ou rechargements peuvent l’invalider. L’ordre des techniques n’est pas modifié. Il n’existe pas de sauvegardes historiques automatiques des presets ; gardez des copies avant de gros changements."}
```

## À lire aussi {#related}

- [Générer un nouvel effet ReShade FX](doc:create)
- [Remplacer un effet FX existant](doc:replace-fx)
- [Dépannage](doc:troubleshooting)
