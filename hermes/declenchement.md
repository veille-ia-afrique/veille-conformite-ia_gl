# Configuration du déclenchement Hermes

Responsable : Marie Rachel. Les commandes suivent la documentation Hermes Agent (tâches planifiées `hermes cron`, skills) ; **vérifier la syntaxe avec `hermes cron --help`** avant de les lancer. La colonne « Statut » est mise à jour après chaque test réel (preuves dans `preuves/`).

## Cohérence avec le fonctionnement du groupe
- Export immédiat : le workflow n8n de Mireille écrit un fichier `ID_titre-court.md` dans `veille/` dès qu'une décision humaine passe à `RETENU`. Hermes met alors à jour les fiches Obsidian (pas de brief).
- Export hebdomadaire : le workflow de Mireille écrit `hebdo_AAAA-MM-JJ.md` le lundi à 8 h. Hermes en fait la synthèse et produit le brouillon, donc **après 8 h**.
- Hermes n'écrit **jamais** dans `valides/` : le relecteur déplace la version corrigée, ce qui déclenche la publication Notion.
- Format des fichiers lus : `docs/format-export-hermes.md`.

## Déclencheurs

| Déclencheur | Condition | Action Hermes | Statut |
|---|---|---|---|
| Données disponibles | Nouveaux fichiers `*.md` dans `veille/` ; vérification toutes les 2 h ou lancement manuel après un export | Lire les éléments `decision_humaine = RETENU`, actualiser les fiches Obsidian, **sans** brief | À tester |
| Brief hebdomadaire | Chaque lundi à 9 h (`0 9 * * 1`), une heure après l'export hebdomadaire de Mireille, ou lancement manuel | Lire `hebdo_*.md` et les éléments de la semaine, actualiser les fiches, écrire `brouillons/brief-AAAA-Sww.md` | À tester |
| Lancement manuel | Démonstration, rattrapage, machine éteinte | Même action que le déclencheur concerné | Testé le 12/12 sur données fictives (JSON, ancien format) ; à refaire au format Markdown |

L'heure du lundi est une proposition à valider avec Fresh Hottest.

## Dossier partagé n8n ↔ Hermes (à confirmer avec Fresh Hottest)
Le workflow de Mireille écrit dans `/home/node/veille/`, chemin **à l'intérieur du conteneur n8n**. Hermes, installé sur l'ordinateur, lit le dossier `veille/` du dépôt. Il faut donc un volume Docker qui relie les deux (à documenter dans `docs/environnement.md`). Tant que ce n'est pas fait, copier les exports à la main dans `veille/`.

## Commandes (à adapter aux chemins réels)

Tâche « fiches » :
```
hermes cron create "every 2h" "Utilise le skill brief-veille, déclencheur « données disponibles » : lis les nouveaux fichiers de veille/ (decision_humaine = RETENU), mets à jour les fiches du coffre, ne produis pas de brief." --name "veille-fiches" --skill brief-veille --deliver local
```

Tâche « brief hebdomadaire » :
```
hermes cron create "0 9 * * 1" "Utilise le skill brief-veille, déclencheur « brief hebdomadaire » : synthétise le fichier hebdo_*.md le plus récent et les éléments RETENU de la semaine, mets à jour les fiches et écris le brouillon dans brouillons/. 300 mots maximum, règles anti-invention." --name "veille-brief-hebdo" --skill brief-veille --deliver local
```

Gestion : `hermes cron list` · `/cron run <job_id>` · `/cron pause <job_id>` · `/cron remove <job_id>`.
`--deliver telegram` n'envoie que le compte rendu de l'agent ; à n'activer qu'après accord de Fresh Hottest (jeton géré par le chef).

## Installation du skill
Créer le skill `brief-veille` dans le dashboard Hermes (page SKILLS) avec le contenu de `hermes/skills/brief-veille/SKILL.md`. La description doit tenir en 60 caractères environ, en une phrase.

## Permissions et confidentialité
- Lecture : `veille/`, le coffre Obsidian (hors notes privées), la fiche de besoin.
- Écriture : `brouillons/` et les fiches du coffre.
- Interdit : `valides/`, `.env`, clés et jetons, `workflows/`, `.git/`, notes privées.
- Le modèle (OpenRouter, clé enregistrée dans la configuration de Hermes, jamais versionnée) ne reçoit que du contenu public : exports de `veille/`. Notes privées Obsidian : à garder hors du dépôt ou dans un dossier privé exclu par `.gitignore`.
- Contenu sensible : modèle local (Ollama) plutôt que modèle externe.

## Vérification du brouillon
```
python hermes/tests/check_brief.py brouillons/brief-AAAA-Sww.md veille/
```
Contrôle : 300 mots max, trois sections, un lien par puce, liens, identifiants, dates, montants et articles présents dans les exports, aucun élément non retenu, aucune conclusion juridique inventée, aucun secret. La relecture humaine suit `docs/checklist-relecture.md`.

## Preuve de test
Voir `hermes/PREUVE-TEST.md`.
