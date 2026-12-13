---
type: technologie
nom: Spring Boot
version-actuelle: "4.1"
sources:
  - https://nvd.nist.gov/vuln/detail/cve-2022-22965
  - https://spring.io/projects/spring-boot
derniere-mise-a-jour: 2026-12-12
---
## Description
Spring Boot est un outil Java qui permet de créer rapidement une application web ou une API. Il configure automatiquement l'essentiel, et il est construit sur le Spring Framework. Il fournit souvent le côté serveur d'un site dont le côté visible est fait avec [[React]].

## Vulnérabilités liées
CVE-2022-22965 (Spring4Shell) : faille critique (score 9,8/10) du Spring Framework, qui touche les applications Spring Boot concernées. Elle permet d'exécuter des commandes à distance sur le serveur. Ajoutée au catalogue KEV de la CISA le 4 avril 2022, car déjà exploitée. Elle exige Java 9 ou plus, Tomcat et un déploiement en fichier WAR. Corrigée dans Spring Boot 2.5.12 et 2.6.6.

## Historique
2014 : version 1.0. Mars 2018 : version 2.0. Fin 2023 : fin du support gratuit de la version 2.x. 2026 : versions 4.0 et 4.1 maintenues.