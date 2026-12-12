# Module Registre Google Sheets, qualification et exports — Mireille

## 1. Structure du Google Sheet (`Veille_Techno_GL_Registre`)
- **Onglet `Registre_Veille`** : 18 colonnes conformes à `docs/contrats-echange.md` (`ID` à `Date_export`).
- **Onglet `Statistiques`** : suivi automatique par formules (`Total collecté`, `Total qualifié`, `Nombre retenus`, `Part retenue (%)`, `Nombre d'urgences`, `Taux d'accord IA / humain (%)`, et `Volume par source`).

## 2. Connexion sécurisée (Compte de service Google)
1. Activer **Google Sheets API** dans Google Cloud Console.
2. Créer un compte de service (`n8n-veille-sheets`) et générer une clé JSON.
3. Partager le Google Sheet en **Éditeur** avec l'adresse e-mail du compte de service.
4. Dans n8n, créer un credential **Google Service Account API** avec `client_email` et `private_key` *(aucune clé ni secret n'est versionné dans ce dépôt)*.

## 3. Workflows n8n livrés
- **`workflows/n8n/export_immediat.json`** : lit `Registre_Veille`, filtre `Decision_humaine = RETENU` et `Statut_export != EXPORTÉ`, génère un fichier Markdown individuel `ID_titre-court.md` dans `/home/node/veille/` (format `docs/format-export-hermes.md`), puis met à jour `Statut_export = EXPORTÉ` et `Date_export`.
- **`workflows/n8n/export_hebdomadaire.json`** : déclenchement hebdomadaire (lundi 08:00) ou manuel, regroupe toutes les lignes `RETENU` dans un fichier consolidé `hebdo_AAAA-MM-JJ.md` dans `/home/node/veille/`.

## 4. Statistiques initiales (jeu de test)
- Éléments collectés / qualifiés : 3 / 3
- Éléments retenus : 2 (66,67 %)
- Taux d'accord IA / humain : 100 %
