# Module collecte, classification et alertes (Zambo)

## Mise en route
1. Lancer n8n dans Codespaces : `npx n8n` (ou le conteneur déjà utilisé au TP), ouvrir le port 5678.
2. Importer `n8n/collecte.json` (menu ⋯ > Import from file), puis `n8n/erreur.json`.
3. Créer les identifiants dans n8n : OpenRouter (clé API), Telegram (jeton @BotFather), Google Service Account (JSON donné par Mireille). Jamais dans Git.
4. Choisir ces identifiants dans les nœuds OpenRouter, Lire registre, Ecrire registre, Alerte Telegram, Prevenir.
5. Le Sheet est le registre commun de Mireille (onglet `Registre_Veille`), déjà renseigné dans les nœuds Lire/Ecrire registre.
6. Colonnes : celles de `docs/contrats-echange.md` (ID … Date_export). Le workflow écrit `Classement_IA` (URGENT, A_LIRE, HORS_SUJET), `Decision_humaine = A_EXAMINER` et `Statut_export = NON_EXPORTÉ` ; un désaccord règle/IA est noté dans `Commentaire_humain`.
7. Partager la feuille avec l'adresse e-mail du compte de service (Éditeur).
8. Réglages du workflow collecte > Error workflow > « Veille - erreur ». Puis Publish / Active.

Si le Codespace est en veille à 8 h, rien ne part : lancer à la main et noter l'incident.

## Les nœuds
| Nœud | Rôle |
|---|---|
| Chaque jour 8h / Lancer a la main | déclencheurs |
| Sources | liste des flux (seul bloc à changer selon le thème) |
| Lire les flux | lit chaque flux ; un flux en panne ne bloque pas les autres |
| Normaliser et filtrer | format commun, 7 jours, doublons du lot, mots-clés |
| Lire registre + Dedoublonner | le lien est la clé ; 25 éléments max par exécution |
| Classer avec IA | urgent / a_lire / hors_sujet, température 0, repli sur hors_sujet |
| Controle croise | marque a_verifier=OUI si règle et IA se contredisent |
| Ecrire registre | ajoute la ligne ; score et décision restent humains |
| Si urgent + Alerte Telegram | titre, lien, raison |

## Ce qui distingue ce module
Double contrôle : une règle par mots-clés surveille l'IA. Les désaccords sont signalés à l'humain,
et `tests/evaluer_ia.py` mesure l'accord (matrice de confusion) au lieu de l'affirmer.

## Test sur 20 éléments
1. Copier 20 lignes du registre ; ajouter la colonne categorie_humaine, remplie sans regarder categorie_ia.
2. Exporter en CSV (séparateur virgule), puis `python tests/evaluer_ia.py echantillon.csv`.
3. Commiter `resultats_ia.md`. Pour un résultat reproductible, remplacer `openrouter/free`
   (modèle tiré au hasard) par un modèle précis terminant par `:free`.

## Limites connues
- Les flux Google News sont des sources secondaires : recouper avec une source officielle.
- Les mots-clés ne comprennent pas le contexte.
- Un urgent peut être alerté alors que l'écriture du registre échoue : surveiller les exécutions.
