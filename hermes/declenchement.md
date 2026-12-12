# Configuration du déclenchement Hermes

Responsable : Marie Rachel. Les commandes ci-dessous suivent la documentation Hermes Agent (tâches planifiées `hermes cron`, skills) ; **vérifier la syntaxe exacte avec `hermes cron --help` sur la machine du groupe** avant de les lancer. Le champ « Statut » est mis à jour après chaque test réel (preuves dans `preuves/`).

## Cohérence avec le fonctionnement du groupe
- Export immédiat (`decision = retenu`) → un fichier JSON apparaît dans `veille/`. Hermes met alors à jour les fiches de connaissance (pas de brief).
- Brief hebdomadaire → le regroupement hebdomadaire sert à la synthèse : Hermes produit le brouillon dans `brouillons/`.
- Hermes n'écrit **jamais** dans `valides/` : le relecteur déplace la version corrigée, ce qui déclenche la publication Notion (module d'Yvan Tiki).

## Déclencheurs

| Déclencheur | Condition | Action Hermes | Statut |
|---|---|---|---|
| Données disponibles | Nouveaux fichiers `*.json` dans `veille/` depuis la dernière exécution ; vérification toutes les 2 h (ou lancement manuel après un export) | Lire les éléments `retenu`, actualiser les fiches Obsidian (`coffre/`), **sans** produire de brief | À tester |
| Brief hebdomadaire | Chaque lundi à 9 h (expression cron `0 9 * * 1`), ou lancement manuel | Lire les éléments retenus de la semaine, actualiser les fiches, produire `brouillons/brief-AAAA-Sww.md` | À tester |
| Lancement manuel | Démonstration, rattrapage, machine éteinte au moment prévu | Même action que le déclencheur concerné | À tester |

Le lundi 9 h est une proposition : à aligner avec Fresh Hottest (calendrier) et Mireille (heure de l'export hebdomadaire, qui doit être **avant** le brief).

## Commandes (à adapter aux chemins de `docs/environnement.md`)

Tâche « fiches » (données disponibles) :
```
hermes cron create "every 2h" "Utilise le skill brief-veille, déclencheur « données disponibles » : lis les nouveaux fichiers de veille/ (decision = retenu), mets à jour les fiches du coffre/, ne produis pas de brief." --name "veille-fiches" --skill brief-veille --deliver local
```

Tâche « brief hebdomadaire » :
```
hermes cron create "0 9 * * 1" "Utilise le skill brief-veille, déclencheur « brief hebdomadaire » : synthétise les éléments retenus des 7 derniers jours de veille/, mets à jour les fiches et écris le brouillon dans brouillons/. Respecte 300 mots maximum et les règles anti-invention." --name "veille-brief-hebdo" --skill brief-veille --deliver local
```

Gestion : `hermes cron list` · `/cron run <job_id>` (lancer maintenant) · `/cron pause <job_id>` · `/cron remove <job_id>`.
Un compte rendu Telegram (`--deliver telegram`) est possible, mais n'envoie que le compte rendu de l'agent, jamais le contenu de `coffre/` ; à n'activer qu'après accord de Fresh Hottest (jeton Telegram géré par le chef).

## Installation du skill
Copier ou lier `hermes/skills/brief-veille/` dans le dossier de skills de Hermes (par défaut `~/.hermes/skills/`) ou déclarer `hermes/skills/` comme dossier de skills externe dans la configuration. Vérifier que `brief-veille` apparaît dans la liste des skills avant de créer les tâches.

## Permissions et confidentialité
- Dossier de travail de l'agent : la racine du dépôt cloné, sans accès au reste du disque.
- Lecture : `veille/`, `coffre/technologies/`, `coffre/vulnerabilites/`, `coffre/modeles/`, `fiche-besoin.yaml`.
- Écriture : `brouillons/`, fiches de `coffre/technologies/` et `coffre/vulnerabilites/`.
- Interdit : `valides/`, `.env`, clés et jetons, `n8n/`, `.git/`, notes privées.
- Le modèle (OpenRouter ou autre, clé `AI_API_KEY` dans `.env`, jamais versionnée) ne reçoit que du contenu public : exports de `veille/` et fiches publiques. **Notes privées Obsidian : à placer hors du coffre versionné ou dans `coffre/_prive/`** (à confirmer avec Bakari Officiel ; à ajouter alors à `.gitignore` par Fresh Hottest).
- Pour des données sensibles : modèle local (Ollama) plutôt que modèle externe.

## Vérification du brouillon
```
python3 hermes/tests/check_brief.py brouillons/brief-AAAA-Sww.md veille/
```
Contrôle automatiquement : 300 mots max, trois sections dans l'ordre, un lien par puce, liens et identifiants/versions présents dans les exports, aucun secret. Le relecteur reste responsable de la vérification humaine (`docs/checklist-relecture.md`).

## Preuve de test
Session Hermes + fiche Obsidian mise à jour + brouillon produit → `preuves/` (procédure et gabarit : `hermes/PREUVE-TEST.md`).
