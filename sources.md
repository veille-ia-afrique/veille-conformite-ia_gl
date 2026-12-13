# Carte des sources — Veille réglementaire IA et données

**Responsable :** Evina (méthode, besoin et sources)
**Dernière mise à jour :** 13 décembre 2026 (adresses testées le jour même)
**Lien avec la fiche besoin :** `fiche-besoin.yaml` · détail juridique de chaque texte : `sources/autorites/registre-sources.md`

## 1. Méthode de sélection

Une source est retenue si elle répond à au moins un besoin de la fiche besoin (nouveau texte, date d'application, ligne directrice, sanction, ratification) sur le périmètre UE / Union africaine / Cameroun.

- **Primaire** : le texte officiel lui-même ou l'autorité qui l'applique. Ce sont elles qui font foi.
- **Secondaire** : média ou agrégateur. Utile pour repérer vite, mais toute information doit être recoupée avec une source primaire avant d'être retenue.
- **Fiabilité (1 à 5)** : 5 = texte officiel ou autorité compétente ; 3 = site spécialisé sérieux mais non officiel ; 1-2 = agrégateur grand public.
- **Pertinence (1 à 5)** : 5 = touche directement nos obligations (AI Act, RGPD, loi camerounaise) ; 1 = contexte lointain.
- **Format** : RSS = collectable automatiquement par n8n ; Page = pas de flux, surveillance par Google News ou contrôle manuel hebdomadaire.

**Bilan : 14 sources, dont 10 primaires (71 %).**

## 2. Les sources

| # | Source | Zone | Type | Format | Adresse | Fiab. | Pert. | Collecte |
|---|---|---|---|---|---|---|---|---|
| 1 | EUR-Lex — AI Act (Règl. 2024/1689) | UE | Primaire (texte) | Page | https://eur-lex.europa.eu/legal-content/FR/ALL/?uri=CELEX:32024R1689 | 5 | 5 | Contrôle manuel + GNews AI Act |
| 2 | EUR-Lex — RGPD (Règl. 2016/679) | UE | Primaire (texte) | Page | https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32016R0679 | 5 | 5 | Contrôle manuel |
| 3 | Commission européenne — cadre réglementaire IA (AI Office) | UE | Primaire (autorité) | Page | https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai | 5 | 5 | GNews Commission |
| 4 | EDPB — Comité européen de la protection des données | UE | Primaire (autorité) | RSS | https://www.edpb.europa.eu/feed/news_en | 5 | 4 | n8n (déjà en place) |
| 5 | CNIL | France / UE | Primaire (autorité) | RSS | https://www.cnil.fr/fr/rss.xml | 5 | 4 | n8n (déjà en place) |
| 6 | EDPS — Contrôleur européen de la protection des données | UE | Primaire (autorité) | RSS | https://www.edps.europa.eu/feed/news_en | 5 | 3 | **À ajouter dans n8n** |
| 7 | Union africaine — Convention de Malabo et ratifications | Afrique | Primaire (texte) | Page | https://au.int/en/treaties/african-union-convention-cyber-security-and-personal-data-protection | 5 | 4 | Contrôle manuel mensuel |
| 8 | Union africaine — Stratégie continentale IA (2024) | Afrique | Primaire (autorité) | Page | https://au.int/en/documents/20240809/continental-artificial-intelligence-strategy | 5 | 3 | Contrôle manuel mensuel |
| 9 | Présidence du Cameroun — Loi n° 2024/017 (données personnelles) | Cameroun | Primaire (texte) | Page | https://www.prc.cm/fr/actualites/actes/lois/7588 | 5 | 5 | Contrôle manuel + GNews Cameroun (proposé) |
| 10 | ANTIC — Agence nationale des TIC (Cameroun) | Cameroun | Primaire (autorité) | Page | https://www.antic.cm/ | 4 | 4 | Contrôle manuel (site parfois inaccessible) |
| 11 | MINPOSTEL — Ministère des Postes et Télécoms (Cameroun) | Cameroun | Primaire (autorité) | Page | https://www.minpostel.gov.cm/ | 4 | 3 | Contrôle manuel |
| 12 | CDP Sénégal — Commission de protection des données | Afrique | Primaire (autorité) | Page | https://www.cdp.sn/ | 4 | 2 | Référence comparative, contrôle rare |
| 13 | artificialintelligenceact.eu (Future of Life Institute) | UE | Secondaire (spécialisé) | RSS | https://artificialintelligenceact.eu/feed/ | 3 | 5 | **À ajouter dans n8n** |
| 14 | Google News — requêtes ciblées (AI Act, RGPD IA, sanctions CNIL, Commission) | Mixte | Secondaire (agrégateur) | RSS | `https://news.google.com/rss/search?q=...` (5 requêtes dans le workflow) | 2 | 4 | n8n (déjà en place) |
| — | CERT-FR | France | Primaire (sécurité) | RSS | https://www.cert.ssi.gouv.fr/feed/ | 5 | 2 | n8n — **peu utile**, voir § 4 |

## 3. Justification de chaque source

1. **EUR-Lex AI Act** — le seul texte qui fait foi pour l'AI Act ; on y vérifie chaque article et chaque date d'application (art. 113) citée par l'IA ou par un média.
2. **EUR-Lex RGPD** — texte de référence pour toute obligation sur les données (bases légales, droits, sécurité, transferts).
3. **Commission / AI Office** — publie les lignes directrices, codes de pratique (IA à usage général) et annonces de calendrier : c'est là qu'apparaissent les changements d'échéance.
4. **EDPB** — lignes directrices et avis qui précisent comment le RGPD s'applique aux modèles d'IA ; flux RSS fiable et régulier.
5. **CNIL** — fiches pratiques IA et RGPD très actionnables pour un développeur, et sanctions qui montrent les priorités de contrôle. En français.
6. **EDPS** — avis sur les textes européens en préparation : signal faible utile pour anticiper.
7. **UA — Convention de Malabo** — cadre africain des données ; le suivi des ratifications indique quels pays s'engagent.
8. **UA — Stratégie continentale IA** — pas contraignante, mais annonce les futurs textes africains sur l'IA (signal faible).
9. **Loi camerounaise 2024/017** — texte national qui s'applique directement à un projet au Cameroun ; délais de mise en conformité à lire dans le texte.
10. **ANTIC** — autorité technique camerounaise : textes d'application, sécurité des systèmes d'information.
11. **MINPOSTEL** — publie les textes et projets de textes numériques au Cameroun.
12. **CDP Sénégal** — autorité africaine de protection des données ancienne et active : sert de comparaison pour anticiper ce que fera l'autorité camerounaise.
13. **artificialintelligenceact.eu** — non officiel, mais suit l'AI Act article par article et signale vite les nouveautés. Toujours recouper avec EUR-Lex ou la Commission.
14. **Google News** — couvre les sources sans flux RSS (EUR-Lex, Commission, sites camerounais). Fiabilité faible : sert seulement à repérer, jamais à prouver.

## 4. Carte fiabilité × pertinence

```mermaid
quadrantChart
    title Carte des sources (fiabilite x pertinence)
    x-axis Pertinence faible --> Pertinence forte
    y-axis Fiabilite faible --> Fiabilite forte
    quadrant-1 Sources coeur
    quadrant-2 Fiables mais peripheriques
    quadrant-3 A eviter
    quadrant-4 A recouper
    EUR-Lex AI Act: [0.95, 0.95]
    EUR-Lex RGPD: [0.92, 0.92]
    Commission AI Office: [0.88, 0.90]
    Loi CM 2024-017: [0.90, 0.86]
    EDPB: [0.75, 0.93]
    CNIL: [0.72, 0.88]
    Malabo UA: [0.70, 0.84]
    ANTIC: [0.70, 0.70]
    EDPS: [0.55, 0.90]
    Strategie IA UA: [0.52, 0.80]
    MINPOSTEL: [0.55, 0.68]
    CDP Senegal: [0.30, 0.70]
    CERT-FR: [0.25, 0.88]
    AIAct.eu: [0.88, 0.55]
    Google News: [0.72, 0.25]
```

| Quadrant | Sources | Usage |
|---|---|---|
| **Cœur** (fiable + pertinent) | EUR-Lex AI Act, EUR-Lex RGPD, Commission, Loi CM 2024/017, EDPB, CNIL, Malabo, ANTIC | Base de tous les briefs ; une info retenue doit pointer vers l'une d'elles |
| **Fiables mais périphériques** | EDPS, Stratégie IA UA, MINPOSTEL, CDP Sénégal, CERT-FR | Signaux faibles, contrôle mensuel |
| **À recouper** (pertinent mais peu fiable) | artificialintelligenceact.eu, Google News | Détection rapide ; recoupement obligatoire avant « retenu » |
| **À éviter** | (aucune retenue) | Blogs de cabinets, réseaux sociaux : exclus par la fiche besoin |

## 5. Propositions pour la collecte (à valider avec Zambo)

- **Ajouter** dans le nœud *Sources* les deux flux RSS testés le 13/12 : EDPS (`https://www.edps.europa.eu/feed/news_en`) et artificialintelligenceact.eu (`https://artificialintelligenceact.eu/feed/`).
- **Ajouter** une requête Google News Cameroun, par exemple `loi protection données personnelles Cameroun`, car aucune source camerounaise n'a de flux RSS.
- **CERT-FR** : déjà filtré sur `/avis/`, il reste surtout des alertes de sécurité hors périmètre. À garder seulement si le bilan montre des éléments retenus, sinon le retirer.
- Écrire dans la colonne `source` du registre **le nom exact de cette carte** (ex. « EDPB », « CNIL », « GNews AI Act ») pour pouvoir compter les éléments par source dans le bilan.

## 6. Suivi de l'utilité des sources (à remplir chaque semaine)

| Semaine | Source | Éléments collectés | Retenus | Remarque |
|---|---|---|---|---|
| S1 | | | | |

Ce tableau alimente la partie « sources utiles ou inutiles » du `bilan.md` (chiffres fournis par Mireille depuis le registre).
