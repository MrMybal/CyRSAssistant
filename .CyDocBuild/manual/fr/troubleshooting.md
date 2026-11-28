---
id: troubleshooting
title: Dépannage
description: Résolvez les problèmes de connexion, compilation, paramètres et documentation.
section: Aide et référence
order: 16
sourceRevision: 5
kind: guide
previous: update
next: reference
---

## Vue d’ensemble {#overview}

Partez du symptôme ci-dessous. Vérifiez l’état visible avant de répéter une modification : un délai dépassé ou une annulation peut laisser des changements précédents actifs.

## Add-on ou manuel local absent {#installation}

```details
{"title": "CyRSAssistant n’apparaît pas", "body": "**Vérification:** Windows x64, ReShade avec support complet des add-ons, véritable dossier de l’exécutable de rendu et Add-ons / Log.\n\n**Correction:** Fermez le jeu et réextrayez le ZIP d’installation correspondant à côté de sa DLL ReShade ; voir [l’installation](doc:install).\n\n**Résultat attendu:** Le panneau CyRSAssistant apparaît dans ReShade."}
```

```details
{"title": "L’aide ne s’ouvre pas, ou le manuel est vide", "body": "**Vérification:** Documentation.html et le dossier DocData complet sont réunis dans CyRSAssistant/Documentation. JavaScript est activé dans le navigateur.\n\n**Correction:** Rétablissez le dossier Documentation complet depuis le ZIP et rouvrez Documentation.html. Gardez scripts, styles et ressources ensemble.\n\n**Résultat attendu:** Commencer ici s’affiche localement sans fournisseur ni serveur."}
```

## Tchat, modèle ou connexion indisponible {#connection}

```details
{"title": "Envoyer est désactivé", "body": "**Vérification:** Fournisseur connecté, texte non vide et aucune demande déjà active.\n\n**Correction:** Connectez-vous, saisissez un message puis attendez ou annulez la demande active.\n\n**Résultat attendu:** Envoyer devient disponible et une seule demande démarre."}
```

```details
{"title": "Session CLI reconnue mais sans réponse", "body": "**Vérification:** Le premier message vérifie l’accès réel au modèle ; détecter une session n’est pas tester l’inférence.\n\n**Correction:** Vérifiez compte, modèle et quota du CLI hors du jeu, puis reconnectez-vous.\n\n**Résultat attendu:** Une petite demande de tchat reçoit une réponse du modèle."}
```

```details
{"title": "La connexion API échoue", "body": "**Vérification:** Adaptateur choisi, base API ou URL Chat Completions complète, modèle réel, clé nécessaire et serveur lancé.\n\n**Correction:** Corrigez les réglages via Déconnecter / modifier. Utilisez HTTPS à distance ; HTTP est accepté seulement sur l’adresse de bouclage. Voir [la connexion fournisseur](doc:connect).\n\n**Résultat attendu:** La session s’initialise et un vrai message aboutit."}
```

```details
{"title": "Le compagnon est inaccessible", "body": "**Vérification:** CyRSAssistantCompanion.exe est à côté de l’add-on. L’absence de signal est annoncée après dix secondes.\n\n**Correction:** Déconnectez et reconnectez après avoir rétabli les fichiers correspondants du paquet.\n\n**Résultat attendu:** Connexion signale de nouveau le service."}
```

```details
{"title": "Un client MCP externe est refusé", "body": "**Vérification:** HTTP est activé avec l’adresse copiée et le bon profil ; un profil à jeton nécessite aussi le jeton copié. L’écriture stdio exige --allow-write.\n\n**Correction:** Alignez [transport et accès](doc:mcp) ; les profils contrôlés peuvent demander une validation dans le jeu.\n\n**Résultat attendu:** Un appel en lecture renvoie l’état ; les écritures autorisées suivent les contrôles du transport."}
```

## Effets ou FX générés inattendus {#effects}

```details
{"title": "Aucune valeur modifiable", "body": "**Vérification:** FX chargés, erreurs de compilation et mode performance de ReShade.\n\n**Correction:** Rechargez après l’installation de fichiers, corrigez les erreurs et quittez le mode performance pour obtenir des valeurs modifiables.\n\n**Résultat attendu:** Effets montre les réglages d’un FX chargé sans erreur. Le tchat reste utilisable sans eux."}
```

```details
{"title": "La source est ambiguë", "body": "**Vérification:** Noms de fichiers dupliqués dans des dossiers de recherche qui se recoupent.\n\n**Correction:** Résolvez les doublons ou identifiez un FX chargé unique avant une modification.\n\n**Résultat attendu:** L’inspection désigne une seule cible exacte."}
```

```details
{"title": "Le FX généré échoue", "body": "**Vérification:** État final de génération et erreur précise du compilateur ou de ReShade Log.\n\n**Correction:** Corrigez cette erreur ou demandez un effet plus simple pris en charge ; voir [les limites de génération](doc:create).\n\n**Résultat attendu:** L’état final identifie un effet compilé et initialisé ; vérifiez ensuite l’image."}
```

```details
{"title": "L’ancien bloom reste actif", "body": "**Vérification:** Avez-vous demandé un ajout ou un remplacement ? Quels fichiers et techniques sont actifs ?\n\n**Correction:** Donnez la cible exacte dans une [demande de remplacement](doc:replace-fx), ou désactivez explicitement la technique indésirable.\n\n**Résultat attendu:** Seule la combinaison d’effets souhaitée reste active."}
```

```details
{"title": "L’annulation n’est plus disponible", "body": "**Vérification:** Une modification, un scan ou un rechargement ultérieur peut invalider son unique état.\n\n**Correction:** Relisez les valeurs ; utilisez une copie du preset si l’annulation suivie n’est plus possible.\n\n**Résultat attendu:** Des réglages connus sont rétablis sans appliquer une modification obsolète."}
```

## Shader natif ou remplacement DX12 refusé {#native-shaders}

```details
{"title": "Empreinte du shader introuvable", "body": "**Vérification:** La scène a-t-elle été rendue après le démarrage ? Une mise à jour du jeu peut changer bytecode et empreintes.\n\n**Correction:** Affichez la scène, actualisez l’inventaire capturé et inspectez l’empreinte actuelle.\n\n**Résultat attendu:** La cible est capturée et identifiée par une analyse du rendu réel."}
```

```details
{"title": "Le remplacement DX12 est refusé", "body": "**Vérification:** Erreur de contrat ou de pipeline et dossier CyRSAssistantRuntime complet avec DXC et son validateur.\n\n**Correction:** Rétablissez les fichiers correspondants manquants. Si le contrat n’est pas pris en charge, gardez ou restaurez l’original ; voir [les limites DX12](doc:dx12-hud).\n\n**Résultat attendu:** Un remplacement compatible est armé, ou l’original reste actif avec une limite expliquée."}
```

## Délai dépassé ou résultat incertain {#timeouts}

Laissez le jeu présenter des images, relisez l’état courant et inspectez la scène avant de réessayer. Restaurez un remplacement inadéquat avec sa commande de restauration. L’état affiché et la scène doivent concorder ; une compilation réussie ne suffit pas.

Pour un signalement reproductible, relevez l’action, l’état visible, le fichier FX exact ou l’empreinte du shader, l’API graphique et les lignes utiles du journal ou du compilateur. Retirez identifiants secrets, chemins personnels et détails privés du tchat avant tout partage.

## À lire aussi {#related}

- [Connecter un fournisseur](doc:connect)
- [Inspecter et régler les effets installés](doc:effects)
- [Inspecter et remplacer les shaders du jeu](doc:native-shaders)
- [Limites et référence technique](doc:reference)
