# Bonus : au-delà du cahier des charges

Quatre ajouts construits le 14/12/2026 en réutilisant la chaîne existante (aucun nouveau secret, aucun nouvel outil).

| # | Bonus | Outil | Fichier | Déclenchement |
|---|---|---|---|---|
| 1 | Assistant Telegram de conformité | Hermes | `hermes/skills/assistant-conformite/SKILL.md` | Message envoyé au bot |
| 2 | Tableau de bord de la qualité de l'IA | n8n + Sheet | `workflows/n8n/bonus_qualite_ia.json` | Lundi 8 h 30 ou à la main |
| 3 | Calendrier des échéances de conformité | n8n | `workflows/n8n/bonus_echeances.json` | Chaque jour 7 h ou à la main |
| 4 | Validation depuis Telegram avec boutons | n8n | `workflows/n8n/bonus_validation_telegram.json` | À la main |

## 1. Assistant Telegram de conformité

On écrit au bot, par exemple « Qu'est-ce qui est urgent cette semaine ? » ou « Quelles obligations de l'AI Act pour un chatbot ? ». Hermes (Claude Haiku 5.5) répond en 10 lignes au plus, **à partir des seuls fichiers du dépôt** (`coffre/textes`, `coffre/themes`, `veille/`, `valides/`), et cite ses sources.

- **Sécurité** : lecture seule ; la section « Notes personnelles » du coffre n'est jamais lue ; s'il ne sait pas, il le dit au lieu d'inventer ; rappel que la veille ne remplace pas le DPO.
- **Coût** : environ 1 centime par question.
- **Mise en place** : compétence copiée dans `%LOCALAPPDATA%\hermes\skills\assistant-conformite\`, modèle par défaut de Hermes réglé sur `anthropic / claude-haiku-5-5`, passerelle redémarrée.

## 2. Tableau de bord de la qualité de l'IA

Le workflow lit le registre et compare, pour chaque ligne décidée par un humain, le classement de l'IA à la décision humaine.

| Mesure | Définition |
|---|---|
| Accord | IA « urgent » ou « à lire » et humain RETENU, ou IA « hors sujet » et humain REJETÉ |
| Vrais urgents | IA URGENT et humain RETENU |
| Faux urgents | IA URGENT mais humain REJETÉ (fausse alerte) |
| Ratés | IA HORS_SUJET mais humain RETENU (information que l'IA aurait fait perdre) |

Il ajoute une ligne dans l'onglet **Qualite_IA** du Sheet (2 graphiques : taux d'accord et erreurs par semaine) et envoie le résumé sur Telegram. Aucun appel à l'IA : c'est du calcul.

Nœuds : Chaque lundi 8h30 / Lancer à la main → Lire registre → Calculer la matrice → (Ajouter au tableau de bord, Résumé Telegram).

## 3. Calendrier des échéances de conformité

Pour chaque élément RETENU qui a une date dans `Echeance_conformite` (ou à défaut `Date_application`, formats `AAAA-MM-JJ` ou `JJ/MM/AAAA`) :

- un fichier agenda **`veille/echeances.ics`** est régénéré chaque jour : il s'importe dans Google Agenda, Outlook ou le téléphone (rappel automatique 7 jours avant) ;
- un **rappel Telegram** part à J-30, J-7, J-1 et le jour J ; lancé à la main, il liste les échéances des 90 prochains jours.

Nœuds : Chaque jour 7h / Lancer à la main → Lire registre → Calculer les échéances → Écrire echeances.ics → Si rappel à envoyer → Rappel Telegram.

Pour l'importer dans Google Agenda : Paramètres → Importer et exporter → Importer → choisir `echeances.ics`.

## 4. Validation depuis Telegram avec boutons

Le workflow prend le prochain élément `A_EXAMINER` du registre (les URGENT d'abord) et l'envoie sur Telegram avec deux boutons **✅ Retenir** / **❌ Rejeter** (opération « Send and wait for response » du nœud Telegram). Le workflow attend le clic, écrit la décision dans le Sheet avec un commentaire daté, puis confirme sur Telegram. Si c'est « Retenir », `export_immediat` crée la fiche dans la minute.

- **Limite connue** : n8n tourne sur le PC sans adresse publique ; le bouton ouvre une page `http://127.0.0.1:5678` (Telegram refuse les boutons vers `localhost`, d'où la variable `WEBHOOK_URL=http://127.0.0.1:5678/` au lancement du conteneur n8n). Le clic doit donc se faire **depuis Telegram Desktop sur le PC** où tourne n8n. En production, il faudrait héberger n8n avec une adresse HTTPS.
- La décision reste humaine : le bouton ne fait que transporter la décision.

## Démonstration (3 minutes)

1. Telegram : poser une question au bot (bonus 1).
2. n8n : ouvrir `bonus_validation_telegram` → Execute → cliquer ✅ Retenir dans Telegram Desktop → la ligne passe à RETENU → le fichier arrive dans `veille/` (bonus 4).
3. n8n : `bonus_qualite_ia` → Execute → message 📊 sur Telegram + onglet Qualite_IA (bonus 2).
4. Sheet : mettre une date proche dans `Echeance_conformite` d'une ligne RETENU → n8n `bonus_echeances` → Execute → message 📅 + `veille/echeances.ics` (bonus 3).
