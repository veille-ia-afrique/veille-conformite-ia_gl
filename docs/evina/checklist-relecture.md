# Checklist de relecture d'un brief

**Préparée par :** Evina, à partir de `fiche-besoin.yaml` · **Intégrée au processus par :** Fresh Hottest
**Utilisation :** le relecteur de la semaine coche chaque point sur le brouillon `brouillons/brief-…md`, corrige, puis déplace la version validée dans `valides/`. Deux commits distincts : brouillon, puis version corrigée.

## A. Exactitude (bloquant : un seul « non » = pas de publication)

- [ ] Chaque ligne a un lien, et le lien s'ouvre.
- [ ] Le lien mène à une **source primaire** (EUR-Lex, Commission, EDPB, CNIL, UA, prc.cm…) ou, à défaut, l'info est marquée « à vérifier ».
- [ ] Les références sont recopiées exactement : numéro de règlement, article, numéro de loi.
- [ ] Chaque date est vérifiée dans le texte, et son type est clair : publication, entrée en vigueur ou application.
- [ ] Aucune obligation, sanction, montant ou échéance n'apparaît sans être écrit dans la source.
- [ ] Ce qui vient de l'IA (interprétation) est distingué de ce que dit le texte.

## B. Utilité pour le destinataire (Lead dev / responsable conformité)

- [ ] Chaque élément « Urgent » ou « À lire » répond à : quoi mettre en conformité, sur quel composant (modèle, données, application), pour quand ?
- [ ] Le domaine IABD ou GL est indiqué.
- [ ] Le classement respecte les critères d'urgence de la fiche besoin (échéance < 3 mois, nouvelle interdiction ou sanction, nouveau texte adopté).
- [ ] Rien d'exclu par la fiche besoin (actu IA générale, vulnérabilités, autres pays, opinions).
- [ ] Pas de jargon juridique inutile ; une phrase par élément.

## C. Forme

- [ ] 300 mots maximum.
- [ ] Sections dans l'ordre : Urgent / À lire / Signaux faibles. Section vide = « Rien cette semaine ».
- [ ] Date ou numéro de semaine dans le titre.
- [ ] Ligne de signature remplie : « Relu par : … le … ».

## D. Sécurité

- [ ] Aucune information interne sur le projet, aucune note privée, aucun nom de client.
- [ ] Aucun secret (clé, jeton, identifiant).

## Journal des corrections (à copier en bas du commit ou du brief validé)

| Ligne / élément | Problème trouvé | Correction | Type (lien, date, invention, classement, forme) |
|---|---|---|---|
| | | | |

Les erreurs de type « invention » ou « classement » sont aussi reportées dans le journal des erreurs IA (Zambo pour le classement, Marie Rachel pour la rédaction Hermes).
