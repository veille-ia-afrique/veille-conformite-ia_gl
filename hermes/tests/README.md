# Tests du module Hermes

- `veille-test/` : 4 exports Markdown **fictifs** (3 `RETENU`, 1 `REJETE`) au format de `docs/format-export-hermes.md`. Ne pas les copier dans `veille/` du dépôt.
- `check_brief.py` : vérifie un brouillon (300 mots, sections, liens, identifiants, dates, montants et articles issus des exports, aucun élément non retenu, aucune conclusion juridique inventée, aucun secret).
- `draft-mauvais-test.md` : brouillon volontairement faux, pour montrer que le vérificateur détecte les erreurs.

```
python hermes/tests/check_brief.py hermes/exemples/brouillon-exemple-donnees-test.md hermes/tests/veille-test/   # CONFORME
python hermes/tests/check_brief.py hermes/tests/draft-mauvais-test.md hermes/tests/veille-test/                  # NON CONFORME
```
