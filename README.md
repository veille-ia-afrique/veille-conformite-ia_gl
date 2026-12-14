# Veille réglementaire : IA et données

## Sujet
La réglementation africaine et européenne de l'IA
et des données, notamment l'AI Act et le RGPD,
appliquée à un projet.

## Objectif
Identifier les obligations réglementaires,
les éléments à mettre en conformité et les échéances.

## Périmètre réglementaire
- Europe : AI Act et RGPD.
- Afrique : Convention de Malabo et législations
  nationales applicables, notamment au Cameroun.

## Domaines de veille

### IABD
Obligations relatives aux modèles d'IA et aux données.

### GL
Obligations relatives aux applications.

## Décision attendue
Que doit-on mettre en conformité et pour quand ?

## Équipe
Projet réalisé par une équipe de 7 membres.

## Outils
Git, GitHub, n8n, Google Sheets, Hermes,
Obsidian, Notion et Telegram.

**Espace Notion public (lecture seule)** : https://rounded-comb-3c2.notion.site/Veille-r-glementaire-IA-et-donn-es-435dd8c96de0803daee8d50d11e6242e

**Bonus (au-delà du cahier des charges)** : assistant Telegram de conformité (Hermes), tableau de bord de la qualité de l'IA, calendrier des échéances (.ics + rappels Telegram), validation depuis Telegram avec boutons. Détails : [docs/bonus.md](docs/bonus.md).

## Destinataire
Lead développeur / responsable conformité (détail : `fiche-besoin.yaml`).

## Schéma de la chaîne
```
Sources (14, voir sources.md) ──chaque jour 8 h──► n8n collecte_classement
   filtre, dédoublonne, classe avec l'IA ──► Telegram (URGENT)
                     │
                     ▼
Google Sheets Registre_Veille ◄── humain : Decision_humaine RETENU / REJETE
                     │ export_immediat (RETENU) + export_hebdomadaire (lundi 8 h)
                     ▼
veille/*.md ──► Hermes (cron lundi 9 h, skill brief-veille) ──► coffre/ (Obsidian)
                     │                                       └► brouillons/brief-AAAA-Sww.md
                     ▼
humain : relecture (docs/evina/checklist-relecture.md) puis déplacement dans valides/
                     │
                     ▼
n8n publication (Local File Trigger) ──► Notion « Briefs » ──► Telegram « brief publié »
```

## Mode d'emploi
1. Copier `.env.example` en `.env` et le remplir (jamais commité).
2. Lancer n8n en montant le dépôt comme dossier partagé : `-v <chemin-du-dépôt>:/home/node/veille`.
3. Importer les workflows de `workflows/n8n/` et choisir les credentials (Google compte de service, modèle, Telegram, Notion).
4. Installer la compétence `hermes/skills/brief-veille/` et créer les tâches cron (`hermes/declenchement.md`).
5. Ouvrir `coffre/` comme coffre Obsidian.
6. Avancement et tâches restantes : `docs/suivi-avancement.md`.
