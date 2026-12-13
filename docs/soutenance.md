# Plan de soutenance (≈ 15 min)

| Temps | Partie | Qui | À montrer en direct |
|---|---|---|---|
| 0:00 | Besoin, destinataire, périmètre, carte des sources | Evina | `fiche-besoin.yaml`, carte fiabilité × pertinence (`sources.md`) |
| 2:00 | Collecte + classement IA + alerte | Zambo | Lancer le workflow à la main, message Telegram URGENT, matrice d'accord IA/humain |
| 4:00 | Registre, qualification, export immédiat | Mireille | Passer une ligne à RETENU → fichier dans `veille/`, onglet Statistiques |
| 6:00 | Analyse Hermes + coffre Obsidian | Marie Rachel, Bakari | Tâche cron, brouillon produit, fiche mise à jour, vue graphe |
| 8:00 | Relecture et validation | Relecteur de la semaine | Diff Git brouillon → version validée, checklist cochée |
| 9:30 | Publication | Yvan | Déplacer dans `valides/` → page Notion + Telegram « brief publié », Radar |
| 11:00 | Architecture, bilan, limites | Fresh Hottest | Schéma du README, chiffres de `bilan.md`, ce qu'on changerait |
| 13:00 | Questions | Tous | |

Lien Notion public à montrer : https://rounded-comb-3c2.notion.site/Veille-r-glementaire-IA-et-donn-es-435dd8c96de0803daee8d50d11e6242e

**Plan B si une démo échoue** (réseau, modèle gratuit limité) : captures dans `preuves/` + historique des exécutions n8n.

**Questions probables du prof** : pourquoi chaque outil ? pourquoi ces sources ? que se passe-t-il si l'IA se trompe (contrôle croisé + décision humaine) ? comment sont protégés les secrets (`.env`, credentials n8n, `.gitignore`) ? pourquoi le modèle cloud ne voit que du public ?
