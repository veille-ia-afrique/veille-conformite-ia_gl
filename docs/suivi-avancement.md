# Suivi d'avancement — état au 13 décembre 2026

## 1. Qui a fait quoi

| Membre | Module | Fait | Statut |
|---|---|---|---|
| Fresh Hottest (teefe sebbatien) | Coordination | README, cahier des charges, contrat d'échange, format d'export Hermes, registre des sources, 8 PR fusionnées | ✅ |
| Evina | Méthode et sources | `fiche-besoin.yaml`, `sources.md` (14 sources, carte), checklist de relecture, gabarit retour destinataire | PR #12 ouverte |
| Mireille | Sheets et exports | Registre `Registre_Veille` + Statistiques, `export_immediat.json`, `export_hebdomadaire.json` | ✅ (PR #9 ouverte : déclencheur 5 min) |
| Zambo (stephane) | Collecte et IA | `collecte_classement.json` (8 sources, classement IA, contrôle croisé, alerte Telegram), `tests/evaluer_ia.py` | PR #10 ouverte |
| Marie Rachel | Hermes | `SKILL.md`, `declenchement.md`, tests `check_brief.py`, preuve | ✅ |
| Bakari Officiel | Obsidian | — | ❌ rien encore |
| Yvan Tiki | Notion et publication | `publication.json`, doc Notion, brief semaine 1 | ✅ (PR #11 ouverte : chat Telegram) |

## 2. Problèmes d'intégration trouvés et corrigés (branche `feat/integration-chaine`)

| Problème | Conséquence | Correction |
|---|---|---|
| La collecte écrivait dans un **autre Sheet** (onglet `registre`, colonnes en minuscules) | Mireille ne voyait jamais les éléments collectés : chaîne coupée | Collecte branchée sur le Sheet commun, onglet `Registre_Veille`, 18 colonnes du contrat, valeurs `URGENT/A_LIRE/HORS_SUJET`, `A_EXAMINER`, `NON_EXPORTÉ`, ID unique |
| Le `SKILL.md` parlait de React / Spring Boot / KEV et lisait des `.json` | Hermes aurait tout ignoré (hors périmètre) et ne lisait pas les exports `.md` de Mireille | Skill réécrit pour le sujet réglementaire et le format `docs/format-export-hermes.md` |
| Pas de coffre Obsidian | Hermes n'a aucune fiche à mettre à jour | Coffre de départ : 2 modèles, 5 fiches textes, 4 thèmes reliés (à reprendre par Bakari) |
| `.gitignore` vide, pas de `.env.example`, `bilan.md`, `brouillons/`, `veille/` | Risque de fuite de secrets ; structure de l'énoncé incomplète | Fichiers ajoutés |
| 3 sources proposées par la carte absentes de la collecte | Pas de source camerounaise collectée | EDPS, artificialintelligenceact.eu, Google News Cameroun ajoutés |

## 3. Ce qui reste à faire pour finir

### A. Une seule fois (cette semaine)
| # | Tâche | Qui | Comment |
|---|---|---|---|
| 1 | Fusionner les PR #9, #10, #11, #12 puis celle d'intégration | Fresh Hottest | GitHub → Pull requests → Merge (fusionner #10 avant l'intégration) |
| 2 | Faire valider `fiche-besoin.yaml` par l'enseignant | Evina | Envoyer le lien du fichier |
| 3 | Dans n8n : importer `collecte_classement.json`, choisir les credentials Google / modèle / Telegram, **activer** le workflow | Zambo | Le Sheet commun doit être partagé avec le compte de service (Éditeur) |
| 4 | Activer `export_immediat` et `export_hebdomadaire` | Mireille | Vérifier qu'ils écrivent dans le dossier partagé `veille/` du dépôt |
| 5 | Lancer n8n avec le **dossier du dépôt** monté : `-v <chemin>/veille-conformite-ia_gl:/home/node/veille` | Fresh Hottest | Pour que n8n, Hermes et le Local File Trigger travaillent sur les mêmes fichiers |
| 6 | Installer la compétence et créer les 2 tâches cron | Marie Rachel | `hermes/declenchement.md` (lundi 9 h = une heure après l'export de 8 h) |
| 7 | Ouvrir `coffre/` dans Obsidian, compléter les fiches, capture de la vue graphe | Bakari | `coffre/README.md` |
| 8 | Créer les pages Notion Radar et À propos (base Briefs existante) | Yvan | Radar en 4 anneaux : corriger, surveiller, informer, écarter |
| 9 | ~~Inviter l'enseignant comme collaborateur~~ | — | Annulé : le prof a demandé à ne plus être invité |

### B. Chaque jour / chaque semaine (c'est ce qui fait la note)
- **Chaque jour** : la collecte tourne à 8 h (PC allumé). Sinon, la lancer à la main et noter l'incident.
- **Tous les 1-2 jours** : le membre de permanence remplit `Decision_humaine` et `Commentaire_humain` (score sur 10 : grille de `fiche-besoin.yaml`).
- **Chaque lundi** : export 8 h → Hermes 9 h → brouillon commité → relecture avec `docs/evina/checklist-relecture.md` → version corrigée dans `valides/` (2e commit) → publication Notion + Telegram automatique.
- **Chaque semaine** : au moins un commit par membre ; Evina remplit le suivi des sources (`sources.md` § 6).

### C. Fin de projet
- `bilan.md` rempli avec les vrais chiffres ; test IA sur 20 éléments (`tests/evaluer_ia.py`) ; captures (historique n8n, Telegram, Notion, graphe) dans `preuves/` ; export .xlsx du registre ; support de soutenance.

## 4. Mise à jour du 13/12/2026 (soir)

| Étape | État | Preuve |
|---|---|---|
| PR #9 à #14 fusionnées dans `main` | ✅ | historique GitHub |
| Collecte + classement IA (11 sources) | ✅ | `preuves/collecte-2026-12-13.json` (446 lus, 20 classés) |
| Registre Google Sheets (compte de service) | ✅ | lignes 12 à 31 de `Registre_Veille` |
| Qualification humaine | ✅ | 20 décisions (4 RETENU, 16 REJETE) par Evina |
| Export immédiat automatique | ✅ | 6 fichiers dans `veille/`, statut `EXPORTÉ` |
| Coffre Obsidian | ✅ (départ) | `coffre/` : 5 textes, 4 thèmes, 2 modèles |
| Espace Notion (Briefs, Radar, À propos) | ✅ | espace « Veille réglementaire IA et données » |
| Publication `valides/` → Notion → Telegram | ✅ activée | à prouver avec le premier brief validé |
| Brief Hermes semaine 50 | ⏳ lundi 6 h | quotas IA gratuits épuisés le 13/12 (OpenRouter 50/j, Gemini 20/j) |
| Bilan chiffré | ✅ | `bilan.md` (70 % d'accord IA / humain) |

**Limite constatée :** les offres gratuites ne suffisent pas pour un agent comme Hermes (10 à 25 requêtes par brief). Pistes : crédit OpenRouter (1 000 requêtes/jour), clé d'un autre membre, ou modèle local (Ollama).
