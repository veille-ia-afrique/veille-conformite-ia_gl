# Bilan du projet — Veille réglementaire IA et données

> Une à deux pages. Chiffres : Mireille (registre) · Sources : Evina · Erreurs IA : Zambo (classement) et Marie Rachel (rédaction) · Consolidation : Fresh Hottest.
> Ne remplir qu'avec des chiffres réels tirés du registre, de n8n et de GitHub.

## 1. Chiffres clés (première semaine réelle : collecte du 13/12/2026)
| Indicateur | Valeur |
|---|---|
| Collectes n8n réussies / prévues | |
| Éléments collectés | 20 nouveaux (446 articles lus sur 11 sources, 56 gardés après filtre 30 jours / doublons) |
| Éléments retenus (part en %) | 4 / 20 (20 %) |
| Alertes urgentes envoyées | 2 éléments classés URGENT par l'IA |
| Briefs publiés dans Notion | |
| Taux d'accord classement IA / décision humaine | 14 / 20 (70 %) : accord = IA URGENT/A_LIRE et RETENU, ou IA HORS_SUJET et REJETE |
| Commits (par membre) | |

## 2. Éléments par source
| Source | Collectés | Retenus | Utile ? |
|---|---|---|---|
| CNIL | 7 | 3 | Oui : source primaire la plus utile |
| GNews Commission | 3 | 1 | Moyen : détecte vite mais source secondaire |
| GNews RGPD IA | 4 | 0 | Non : doublons de la CNIL |
| EDPS | 3 | 0 | Non pour l'instant : actualités institutionnelles |
| CERT-FR | 2 | 0 | Non : vulnérabilités hors périmètre, à retirer |
| GNews sanctions | 1 | 0 | Faible |

Sources utiles : … · Sources peu utiles : … (voir `sources.md` § 6)

## 3. Erreurs de l'IA repérées
| Date | Élément | Erreur (classement, invention, date…) | Correction |
|---|---|---|---|
| 13/12 | 6 éléments classés A_LIRE (presse secondaire, événements, doublons) | Classement trop large : l'IA ne distingue pas actualité et obligation | REJETE par l'humain ; préciser la catégorie A_LIRE dans le prompt |
| 13/12 | PANAME (même info, 3 liens) | Classé à la fois A_LIRE et HORS_SUJET : incohérence | Une seule ligne retenue (source CNIL) |
| 13/12 | Doublons Google News / CNIL | Dédoublonnage par lien seulement | Ajouter un dédoublonnage par titre |
| 13/12 | Ligne 18 saisie « RETENUE » | Erreur humaine de saisie : l'export l'aurait ignorée | Corrigée en RETENU ; ajouter une liste déroulante dans le Sheet |

## 4. Corrections humaines des briefs
Écart entre brouillons Hermes et versions validées (commits brouillon → valides) : …

## 5. Ce qui a marché / ce qui n'a pas marché
- 

## 6. Ce que nous changerions
- 
