# Preuve de test Hermes

Aucune preuve n'est fournie dans ce fichier : elle vient d'une **vraie** exécution de Hermes.

## Procédure (15 à 20 minutes)
1. Skill `brief-veille` créé dans Hermes avec le contenu de `hermes/skills/brief-veille/SKILL.md` (page SKILLS).
2. Entrées : de préférence un vrai export de Mireille ; sinon les fichiers `hermes/tests/veille-test/*.md` (fictifs), à lire **sur place**, sans les copier dans `veille/`.
3. Dans CHAT : « Utilise le skill brief-veille. Lis les fichiers `.md` du dossier `<chemin complet>\hermes\tests\veille-test` et écris le brief dans `<chemin complet>\hermes\exemples\brouillon-hermes-test.md`. 300 mots maximum. »
4. Contrôle : `python hermes/tests/check_brief.py hermes/exemples/brouillon-hermes-test.md hermes/tests/veille-test/` → `CONFORME`.
5. Captures dans `preuves/` : session Hermes, brouillon, résultat de `check_brief.py`, page SKILLS.
6. Erreur de Hermes (invention, dépassement de mots, mauvais format) : la noter dans `docs/journal-erreurs-ia.md` (type « rédaction »), corriger le skill, relancer.

## Résultats

| Date | Entrées | Brouillon | check_brief.py | Captures |
|---|---|---|---|---|
| 12/12/2026 | Données fictives, ancien format JSON (sujet GL) | `exemples/brouillon-hermes-test.md` | CONFORME (74 mots) | `preuves/` |
| | Données fictives, format Markdown réglementaire | | | |
