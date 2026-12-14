---
type: technologie
nom: Vite
version-actuelle: "8.3"
sources:
  - https://www.cisa.gov/news-events/alerts/2026/12/11/cisa-adds-one-known-exploited-vulnerability-catalog
  - https://vite.dev/releases
derniere-mise-a-jour: 2026-12-12
---
## Description
Vite est un outil pour développer des sites web modernes. Il lance un serveur local rapide pendant la création du site, puis prépare le site final pour la mise en ligne. Il s'installe avec [[npm]] et sert souvent à construire des projets [[React]].

## Vulnérabilités liées
CVE-2026-140097 : faille critique (score 9,1/10) dans le serveur de développement de Vite. Elle touche les projets dont le serveur est ouvert au réseau (option --host). Un attaquant sans compte peut exécuter des commandes avec une simple requête. Ajoutée au catalogue KEV de la CISA le 11 décembre 2026, car déjà exploitée. Corrigée dans les versions 6.4.6, 7.3.8, 8.1.7, 8.2.5 et 8.3.7.

## Historique
Février 2021 : version 2.0. Juin 2025 : version 7. 12 mars 2026 : version 8. 23 juin 2026 : version 8.1. 11 décembre 2026 : faille CVE-2026-140097 ajoutée au KEV.