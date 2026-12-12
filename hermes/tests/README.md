# Tests du module Hermes

- `veille-test/` : 4 exports JSON **fictifs** (3 `retenu`, 1 `rejete`) au format attendu dans `veille/` : `id, date, source, titre, lien, categorie_ia, score, decision, commentaire`. Ne pas les commiter dans `veille/`.
- `check_brief.py` : vérifie un brouillon (300 mots, sections, liens, identifiants et versions issus des exports, aucun secret, aucun élément non retenu).
- `draft-mauvais-test.md` : brouillon volontairement faux, pour montrer que le vérificateur détecte les erreurs.

```
python3 hermes/tests/check_brief.py hermes/exemples/brouillon-exemple-donnees-test.md hermes/tests/veille-test/   # CONFORME
python3 hermes/tests/check_brief.py hermes/tests/draft-mauvais-test.md hermes/tests/veille-test/                  # NON CONFORME
```

Le format JSON des exports est une **proposition** à confirmer avec Mireille (workflow d'export) avant l'intégration.
