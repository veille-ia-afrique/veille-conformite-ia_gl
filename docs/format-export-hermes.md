# Format standard d'export vers Hermes

**Projet :** Veille réglementaire — IA et données  
**Version :** 1.0  
**Statut :** Référence technique

## 1. Objectif

Définir un format standard pour les informations réglementaires exportées depuis Google Sheets vers le dossier `veille/`.

Ce format permet à Hermes de lire, comprendre et exploiter les informations retenues afin d'alimenter le coffre Obsidian et de préparer les briefs de veille.

## 2. Format des fichiers

- Format : Markdown (`.md`).
- Encodage : UTF-8.
- Un fichier par information réglementaire.
- Chaque fichier doit posséder un identifiant unique.

## 3. Convention de nommage

Format :

`ID_titre-court.md`

Exemple :

`VEILLE-001_ai-act-obligations-transparence.md`

L'identifiant doit rester unique et stable afin de faciliter le suivi des informations.

## 4. Structure obligatoire d'un fichier exporté

Chaque fichier doit respecter le modèle suivant :

```markdown
---
id: VEILLE-001
titre: "Titre de l'information"
source: "Nom de l'autorité"
url: "https://exemple.org"
date_publication: "AAAA-MM-JJ"
date_collecte: "AAAA-MM-JJ"
pays_juridiction: "Union européenne"
domaine: "IABD"
reglementation: "AI Act"
classement_ia: "A_LIRE"
decision_humaine: "RETENU"
date_export: "AAAA-MM-JJ"
---

# Titre de l'information

## Résumé
Résumé de l'information réglementaire.

## Obligation identifiée
Obligation éventuellement identifiée dans le texte.

## Date d'application
Date connue ou mention « À vérifier ».

## Échéance de conformité
Échéance connue ou mention « À vérifier ».

## Analyse préliminaire
Éléments à examiner concernant le projet.

## Points à vérifier
- Applicabilité juridique.
- Acteurs concernés.
- Obligations précises.
- Échéances.

## Source originale
Lien vers le document officiel.
```

## 5. Règles de transmission

1. Google Sheets constitue le registre central.
2. Seules les informations dont la décision humaine est `RETENU` sont exportées comme éléments retenus.
3. L'export est effectué immédiatement après la décision `RETENU`.
4. Un export hebdomadaire complémentaire est maintenu.
5. Les fichiers sont déposés dans le dossier `veille/`.
6. Hermes lit les fichiers présents dans ce dossier.

## 6. Règles de qualité

- Ne jamais inventer une source, une obligation ou une date.
- Conserver l'URL originale.
- Respecter les noms des champs définis dans ce document.
- Conserver le même identifiant dans Google Sheets et dans le fichier Markdown.
- Distinguer les dates de publication, d'application et de conformité.
- Indiquer « À vérifier » lorsqu'une information n'est pas confirmée.
- Ne pas présenter une analyse générée par IA comme une conclusion juridique validée.

## 7. Responsabilités

- **Mireille :** qualification humaine et gestion des informations retenues dans Google Sheets.
- **Zambo :** automatisation de la collecte et de l'export via n8n.
- **Marie Rachel :** exploitation des fichiers exportés avec Hermes.
- **Fresh Hottest :** définition du format commun et vérification de l'intégration.

## 8. Résultat attendu

Hermes doit pouvoir lire chaque fichier sans ambiguïté, retrouver sa source originale, identifier son domaine réglementaire et exploiter les informations pour préparer les notes et briefs de veille.