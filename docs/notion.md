# Documentation - Espace Notion et publication

## 1. Vitrine publique
- **Espace Notion** : Veille IA & données : AI Act, RGPD
- **Lien de consultation publique** : https://immediate-spike-35a.notion.site

## 2. Structure de l'espace
- **A propos** : présentation du sujet (IA Act, RGPD), des destinataires (direction technique / DPO) et des sources réglementaires (JOUE, CNIL, EDPB, CERT-FR).
- **Radar** : cartographie des obligations et évolutions réglementaires réparties en 4 anneaux (*Adopter*, *Essayer*, *Évaluer*, *Attendre*), mise à jour après chaque brief validé.
- **Briefs (Base de données)** :
  - `Titre` : intitulé du brief hebdomadaire
  - `Semaine` : date ou numéro de semaine du brief
  - `Actions de conformité` : actions prioritaires identifiées
  - `Lien GitHub` : lien direct vers le fichier validé dans `valides/`

## 3. Permissions et sécurité
- **Périmètre de publication** : seuls les briefs relus et validés déposés dans le dossier `valides/` sont publiés automatiquement sur Notion. Les brouillons (`brouillons/`) et les notes privées restent strictement internes.
- **Intégration API** : connexion interne `Veille n8n` restreinte uniquement à l'espace de veille (`Shared (1 page)`).
- **Gestion des secrets** : le jeton API Notion est stocké exclusivement dans les credentials de l'instance n8n (jamais versionné dans GitHub ni partagé publiquement).
