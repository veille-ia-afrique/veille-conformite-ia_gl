# Contrat d’échange entre n8n et Google Sheets

**Statut :** Référence technique du projet  
**Version :** 1.0  
**Responsable :** Fresh Hottest — Coordination et intégration

## 1. Objectif

Ce document définit le format commun d'échange entre le workflow n8n et le registre Google Sheets.

Il garantit la compatibilité entre les modules de collecte, de qualification, de classification et d'exportation des informations réglementaires.

Ce contrat constitue la référence à respecter lors du développement et de l'intégration des modules.

## 2. Répartition des responsabilités

### Zambo — Collecte et automatisation avec n8n

- Collecter les informations provenant des sources réglementaires.
- Détecter et éviter les doublons.
- Proposer une classification automatique des informations.
- Enregistrer les informations dans Google Sheets.
- Déclencher une alerte Telegram lorsqu'une information est classée urgente.
- Assurer la transmission des informations retenues vers le dossier `veille/`.

### Mireille — Registre Google Sheets et qualification

- Mettre en place et gérer le registre de veille.
- Organiser les informations collectées.
- Effectuer la qualification humaine.
- Assurer le suivi des décisions et des exports.
- Produire les exports hebdomadaires et les statistiques.

### Fresh Hottest — Coordination et intégration

- Définir les formats communs d'échange.
- Veiller à la compatibilité des différents modules.
- Coordonner l'intégration entre les membres.
- Vérifier le fonctionnement global du système.

## 3. Structure du registre Google Sheets

**Nom de l'onglet :** `Registre_Veille`

| Colonne | Description |
|---|---|
| `ID` | Identifiant unique de l'information |
| `Titre` | Titre de l'information réglementaire |
| `URL` | Lien vers la source originale |
| `Source` | Autorité ou organisme émetteur |
| `Date_publication` | Date de publication de l'information |
| `Date_collecte` | Date de collecte par n8n |
| `Pays_Juridiction` | Pays ou juridiction concernés |
| `Domaine` | IABD ou GL |
| `Reglementation` | AI Act, RGPD, Convention de Malabo ou législation nationale |
| `Resume_IA` | Résumé généré par l'IA |
| `Obligation_identifiee` | Obligation réglementaire identifiée |
| `Date_application` | Date d'application de la disposition |
| `Echeance_conformite` | Échéance de mise en conformité, si déterminée |
| `Classement_IA` | Classification automatique proposée |
| `Decision_humaine` | Décision après qualification humaine |
| `Commentaire_humain` | Commentaire ou justification |
| `Statut_export` | État de l'exportation |
| `Date_export` | Date de l'exportation |

## 4. Valeurs autorisées

### Classement automatique — `Classement_IA`

- `URGENT`
- `A_LIRE`
- `HORS_SUJET`

### Décision humaine — `Decision_humaine`

- `A_EXAMINER`
- `RETENU`
- `REJETE`

### Statut d'export — `Statut_export`

- `NON_EXPORTÉ`
- `EXPORTÉ`
- `ERREUR`

## 5. Flux de fonctionnement

1. n8n collecte les informations réglementaires.
2. Le workflow vérifie les doublons.
3. L'IA propose un classement : urgent, à lire ou hors sujet.
4. Les informations sont enregistrées dans Google Sheets.
5. Mireille effectue la qualification humaine dans le registre.
6. Lorsqu'une information reçoit la décision `RETENU`, elle est exportée immédiatement vers le dossier `veille/`.
7. Hermes peut ensuite exploiter les informations exportées.
8. Un export hebdomadaire permet également de conserver une synthèse régulière des informations retenues.

## 6. Règles de gestion

- Chaque information doit posséder un identifiant unique.
- L'URL de la source originale doit être conservée.
- Une même information ne doit pas être enregistrée plusieurs fois.
- Les dates inconnues ne doivent jamais être inventées.
- Une échéance non vérifiée doit rester vide ou être indiquée comme « À vérifier ».
- Le classement de l'IA constitue une suggestion et ne remplace pas la décision humaine.
- Seules les informations ayant la décision `RETENU` sont exportées vers Hermes comme éléments validés pour traitement.
- Les erreurs d'exportation doivent être signalées et pouvoir être traitées.

## 7. Règles d'intégration

Les modules n8n et Google Sheets doivent respecter :

- Les noms exacts des colonnes définis dans ce document.
- Les valeurs autorisées pour les champs de classification et de décision.
- Le format des dates.
- L'identifiant unique de chaque information.
- Le mécanisme d'export immédiat et hebdomadaire.

Toute modification du format d'échange doit être répercutée dans les modules concernés afin de préserver leur compatibilité.

## 8. Résultat attendu

À travers ce contrat, le système doit permettre :

- Une collecte automatisée des informations réglementaires.
- Une centralisation dans Google Sheets.
- Une qualification humaine des informations.
- Une transmission immédiate des éléments retenus vers Hermes.
- Une alimentation régulière du système de veille.
- Une intégration cohérente entre les différents modules du projet.