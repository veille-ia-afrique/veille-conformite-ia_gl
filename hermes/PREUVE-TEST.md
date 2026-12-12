# Preuve de test Hermes (à exécuter par Marie Rachel)

Aucune preuve n'est fournie dans ce fichier : elle doit venir d'une **vraie** exécution de Hermes. Durée prévue : 20 à 30 minutes.

## Procédure
1. Se placer à la racine du dépôt cloné. Vérifier que `.env` existe en local (jamais commité) et que `hermes` démarre.
2. Installer le skill (voir `declenchement.md`) et vérifier qu'il est listé.
3. Préparer des entrées :
   - données réelles si Mireille a déjà exporté dans `veille/` ;
   - sinon, copier `hermes/tests/veille-test/*.json` dans `veille/` **pour le test seulement** (données fictives, ne pas les commiter dans `veille/`).
4. Dans une session Hermes, lancer : « Utilise le skill brief-veille : actualise les fiches du coffre à partir de veille/ puis écris le brouillon de la semaine dans brouillons/. »
5. Contrôler le brouillon : `python3 hermes/tests/check_brief.py brouillons/brief-AAAA-Sww.md veille/` → doit afficher `CONFORME`.
6. Ouvrir une fiche modifiée du coffre : une ligne a été ajoutée dans `## Historique`, les liens `[[...]]` sont intacts.
7. Tester la tâche planifiée : `/cron run <job_id>` et noter le résultat dans `hermes cron list`.
8. Captures à placer dans `preuves/` : session Hermes (commande + réponse), brouillon généré, fiche mise à jour (diff Git ou Obsidian), résultat de `check_brief.py`, `hermes cron list`.
9. Si Hermes fait une erreur (invention, dépassement de mots, mauvais format) : la consigner dans `docs/journal-erreurs-ia.md` (type « rédaction »), corriger le skill, relancer.

## Résultat du test (à remplir)

| Date et heure | Entrées utilisées | Commande lancée | Brouillon produit | check_brief.py | Fiches modifiées | Captures (`preuves/…`) |
|---|---|---|---|---|---|---|
| | | | | | | |
