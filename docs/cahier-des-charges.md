
# Cahier des charges
## Projet de veille réglementaire sur l'intelligence artificielle et la protection des données en Afrique et en Europe

### 1. Contexte du projet

L'évolution rapide des technologies numériques, notamment de l'intelligence artificielle et du traitement des données personnelles, entraîne l'apparition de nouvelles exigences réglementaires à travers le monde.

En Europe, le règlement sur l'intelligence artificielle (AI Act) et le règlement général sur la protection des données (RGPD) définissent des obligations pour les organisations qui développent, fournissent ou utilisent des systèmes d'intelligence artificielle et des applications traitant des données personnelles.

En Afrique, plusieurs instruments régionaux et législations nationales encadrent également ces domaines. On peut notamment citer la Convention de l'Union africaine sur la cybersécurité et la protection des données personnelles, dite Convention de Malabo, ainsi que les différentes législations nationales applicables.

La diversité de ces réglementations, leurs évolutions et leurs différentes dates d'application rendent nécessaire la mise en place d'un dispositif de veille permettant d'identifier les textes pertinents, les obligations applicables et les échéances correspondantes.

Le présent projet vise donc à concevoir un système automatisé de veille réglementaire couvrant les cadres africains et européens, afin d'aider les équipes techniques et les responsables de conformité à mieux anticiper leurs obligations.

### 2. Problématique



Les équipes chargées du développement logiciel et de l'intelligence artificielle peuvent rencontrer des difficultés pour :

- Suivre les évolutions réglementaires africaines et européennes.
- Identifier les textes applicables à leurs projets.
- Distinguer les obligations concernant les modèles et les données de celles concernant les applications.
- Déterminer les mesures de mise en conformité nécessaires.
- Identifier les dates d'application et les échéances à respecter.

La problématique centrale est donc :

**Comment automatiser la veille réglementaire africaine et européenne afin d'identifier les obligations applicables à un projet, les éléments à mettre en conformité et les échéances correspondantes ?**

### 3. Objectifs du projet

#### 3.1. Objectif général

Concevoir et mettre en place un système automatisé de veille réglementaire couvrant les cadres africains et européens relatifs à l'intelligence artificielle, à la protection des données personnelles et aux applications numériques, afin d'identifier les obligations potentiellement applicables à un projet, les composants concernés, les actions de mise en conformité et les échéances correspondantes.

#### 3.2. Objectifs spécifiques

Le système devra permettre de :

1. Collecter automatiquement les informations provenant de sources réglementaires et institutionnelles officielles ou reconnues en Afrique et en Europe.
2. Identifier les textes et dispositions pertinents, en distinguant les instruments régionaux, les réglementations européennes et les législations nationales.
3. Filtrer les doublons et les informations non pertinentes.
4. Classer les informations selon les domaines internes du projet : IABD (modèles et données) et GL (applications).
5. Utiliser l'intelligence artificielle via OpenRouter pour assister l'analyse et l'extraction des obligations, des acteurs concernés et des échéances.
6. Enregistrer les informations et leurs références dans un registre centralisé.
7. Permettre la qualification et la validation humaines des informations collectées.
8. Analyser l'applicabilité potentielle des obligations en fonction du pays, du secteur, du rôle de l'organisation et des caractéristiques du projet.
9. Associer les obligations validées aux composants concernés : modèles, données, traitements et applications.
10. Identifier les mesures de mise en conformité et les échéances à suivre.
11. Produire des synthèses, des rapports et des notifications périodiques ou déclenchées par des événements importants.

### 4. Périmètre fonctionnel

#### 4.1. Fonctionnalités incluses

Le système de veille réglementaire devra proposer les fonctionnalités suivantes :

1. Collecter automatiquement les informations provenant de sources réglementaires et institutionnelles africaines et européennes.

2. Filtrer les informations collectées afin d'éliminer les doublons et les contenus non pertinents.

3. Identifier la réglementation concernée : réglementation africaine ou européenne, IA Act, RGPD et autres textes applicables.

4. Classer les informations selon les domaines :
   - IABD : obligations relatives aux modèles d'intelligence artificielle et aux données.
   - GL : obligations relatives aux applications.

5. Utiliser l'intelligence artificielle pour extraire les obligations, les acteurs concernés, les mesures à prendre et les échéances.

6. Permettre une qualification et une validation humaines des informations collectées.

7. Associer les obligations validées aux composants d'un projet : modèles, données, traitements et applications.

8. Identifier les actions de mise en conformité nécessaires et les échéances applicables.

9. Générer des rapports et des synthèses périodiques.

10. Envoyer des notifications concernant les nouvelles obligations et les échéances importantes.

#### 4.2. Utilisateurs du système

Le système sera principalement destiné aux utilisateurs suivants :

- Le responsable de conformité : il consulte les obligations et suit les actions de mise en conformité.
- Le responsable technique ou Lead développeur : il identifie les modifications nécessaires sur les applications et les composants techniques.
- L'analyste de veille : il examine les informations collectées et vérifie leur pertinence.
- L'administrateur : il supervise les automatisations, les sources et le fonctionnement général du système.

#### 4.3. Fonctionnalités exclues

Le système ne devra pas :

- Remplacer un juriste ou un professionnel du droit.
- Garantir automatiquement la conformité juridique d'une organisation.
- Prendre seul des décisions définitives sur l'applicabilité d'un texte.
- Inventer des obligations ou des dates d'échéance.
- Modifier automatiquement le code source des applications surveillées.

Les résultats de l'intelligence artificielle devront être vérifiés et validés par un humain avant toute décision importante.

#### 4.4. Périmètre géographique et réglementaire

Le système couvrira les réglementations africaines et européennes relatives à l'intelligence artificielle, aux données personnelles et aux applications numériques.

Il prendra notamment en compte :

- Le règlement européen sur l'intelligence artificielle (IA Act).
- Le règlement général sur la protection des données (RGPD).
- La Convention de Malabo.
- Les législations nationales africaines applicables.
- Les autres textes et recommandations institutionnelles pertinents.

L'applicabilité de chaque texte devra être étudiée en fonction du pays, de l'activité, du rôle de l'organisation et du projet concerné.


### 5. Exigences non fonctionnelles

Le système devra respecter les exigences de qualité suivantes :

#### 5.1. Fiabilité

Les informations collectées devront provenir de sources officielles,
institutionnelles ou reconnues.

Les résultats produits par l'intelligence artificielle devront être
considérés comme des propositions d'analyse et non comme des vérités
juridiques automatiquement validées.

#### 5.2. Sécurité

Les accès aux différents outils devront être protégés.

Les clés API, mots de passe et jetons d'authentification devront
être conservés de manière sécurisée et ne devront jamais être
publiés dans le dépôt GitHub.

#### 5.3. Traçabilité

Chaque information importante devra comporter :

- Le nom de la source.
- Le lien vers le document officiel.
- La date de publication ou de mise à jour, lorsqu'elle est disponible.
- La date de collecte.
- La référence de l'article ou de la disposition concernée.
- Le statut de validation humaine.

#### 5.4. Confidentialité

Le système devra limiter la collecte et le stockage des données
personnelles aux informations strictement nécessaires.

Les informations confidentielles relatives aux projets analysés
devront être protégées contre les accès non autorisés.

#### 5.5. Disponibilité

Les mécanismes de collecte et de traitement devront pouvoir
fonctionner selon une fréquence définie.

En cas d'indisponibilité d'une source ou d'un service externe,
le système devra signaler l'erreur et permettre une nouvelle tentative.

#### 5.6. Maintenabilité et évolutivité

L'architecture devra permettre :

- L'ajout de nouvelles sources réglementaires.
- L'intégration de nouvelles réglementations africaines et européennes.
- La modification des workflows.
- L'évolution des critères de classification.
- L'ajout de nouvelles fonctionnalités sans reconstruire
  entièrement le système.

#### 5.7. Explicabilité des résultats

Chaque obligation identifiée devra être accompagnée
d'une justification permettant à l'utilisateur de comprendre
pourquoi elle a été retenue.

Les résultats devront distinguer les faits issus des textes,
les interprétations proposées par l'IA et les décisions validées
par un humain.

### 6. Architecture générale du système

#### 6.1. Présentation générale

Le système reposera sur une architecture modulaire composée de plusieurs outils interconnectés. Chaque outil aura un rôle précis dans le processus de veille réglementaire, depuis la collecte des informations jusqu'à leur analyse, leur validation et leur diffusion.

L'automatisation des échanges entre les différents composants sera principalement assurée par n8n.

#### 6.2. Composants de l'architecture

Les principaux composants du système sont les suivants :

**1. Sources réglementaires**

Elles constituent le point de départ de la veille. Elles comprennent les sites officiels des institutions africaines et européennes, les autorités de protection des données et les organismes chargés de la réglementation de l'intelligence artificielle.

**2. n8n — Outil d'automatisation**

n8n assurera l'orchestration des workflows. Il permettra de collecter les informations, de les filtrer, de déclencher leur traitement et de transmettre les résultats aux différents outils.

**3. Intelligence artificielle**

Un service OpenRouter sera utilisé pour analyser les informations collectées, identifier les sujets pertinents, extraire les obligations réglementaires et proposer une classification selon les domaines IABD et GL.

**4. Google Sheets — Registre central**

Google Sheets servira de registre opérationnel pour enregistrer les informations collectées, leurs sources, les obligations identifiées, les échéances et les décisions de qualification humaine.

**5. Qualification humaine**

Un membre de l'équipe examinera les informations proposées par le système et décidera de leur pertinence. Une information retenue déclenchera immédiatement les traitements suivants.

**6. Hermes — Analyse et exploitation des informations**

Hermes interviendra dans l'analyse approfondie des informations retenues et contribuera à leur exploitation dans le processus de veille.

**7. Obsidian — Base de connaissances**

Obsidian permettra d'organiser et de conserver les connaissances réglementaires, les analyses et les liens entre les différentes obligations.

**8. Notion — Publication**

Notion servira à organiser et à publier les informations validées, les synthèses et les rapports destinés aux utilisateurs.

**9. Telegram — Notifications**

Telegram permettra de transmettre des notifications aux membres de l'équipe concernant les nouvelles informations importantes et les échéances réglementaires.

**10. GitHub — Gestion du projet**

GitHub assurera le suivi des modifications, la collaboration entre les membres de l'équipe et la conservation du code source, de la documentation et des workflows exportés.

#### 6.3. Fonctionnement général du processus

Le processus de veille suivra les étapes suivantes :

1. Collecte des informations depuis les sources réglementaires africaines et européennes.
2. Filtrage des informations et suppression des doublons.
3. Analyse et classification assistées par l'intelligence artificielle.
4. Enregistrement des informations dans Google Sheets.
5. Qualification et validation humaine.
6. Transmission immédiate des informations retenues vers les étapes d'analyse et d'exploitation.
7. Mise à jour de la base de connaissances.
8. Préparation des synthèses et des rapports.
9. Vérification humaine des résultats avant publication.
10. Publication dans Notion et diffusion des notifications sur Telegram.

En complément du traitement immédiat des informations retenues, le système produira une synthèse consolidée et un rapport hebdomadaire.

#### 6.4. Principe de validation

L'intelligence artificielle assistera l'équipe dans l'analyse des textes réglementaires, mais ne prendra pas seule les décisions définitives concernant leur applicabilité ou la conformité d'un projet.

Toute conclusion importante devra être vérifiée et validée par un membre habilité de l'équipe.

### 7. Technologies et outils utilisés

Le projet s'appuiera sur plusieurs technologies et outils permettant d'automatiser la veille réglementaire, d'analyser les informations collectées et de faciliter leur exploitation par les membres de l'équipe.

#### 7.1. Outils d'automatisation et d'intelligence artificielle

- **n8n :** plateforme d'automatisation utilisée pour concevoir et exécuter les workflows de veille.
- **OpenRouter :** passerelle permettant de connecter n8n à différents modèles d'intelligence artificielle pour l'analyse et la classification des informations.

#### 7.2. Outils de stockage et de gestion des connaissances

- **Google Sheets :** utilisé comme registre central pour enregistrer et suivre les informations collectées.
- **Obsidian :** utilisé pour organiser et conserver les connaissances réglementaires et les analyses.
- **Notion :** utilisé pour structurer et publier les synthèses et les rapports validés.

#### 7.3. Outil de communication

- **Telegram :** utilisé pour diffuser les notifications et les alertes aux membres de l'équipe.

#### 7.4. Outil d'analyse complémentaire

- **Hermes :** utilisé comme outil complémentaire pour approfondir l'analyse et exploiter les informations retenues.

#### 7.5. Outil de collaboration et de versionnement

- **Git :** utilisé pour suivre les modifications apportées aux fichiers du projet.
- **GitHub :** utilisé pour héberger le dépôt du projet, centraliser les contributions et faciliter le travail collaboratif des sept membres de l'équipe.

#### 7.6. Gestion des accès et des identifiants

Les clés API, les mots de passe et les jetons d'authentification nécessaires aux différents services devront être conservés de manière sécurisée.

Aucun identifiant confidentiel ne devra être enregistré dans le dépôt GitHub.

### 8. Livrables attendus

À la fin du projet, les livrables suivants devront être disponibles :

#### 8.1. Workflows d'automatisation

Des workflows n8n permettant :
- La collecte automatique des informations réglementaires.
- Le filtrage et la suppression des doublons.
- L'analyse et la classification avec OpenRouter.
- L'enregistrement des résultats dans Google Sheets.
- Le déclenchement des traitements après validation humaine.
- L'envoi des notifications sur Telegram.
- La préparation des synthèses et des rapports périodiques.

#### 8.2. Registre réglementaire

Un registre centralisé dans Google Sheets contenant notamment :
- Le titre de l'information.
- La réglementation concernée.
- Le pays ou la zone géographique.
- La source officielle.
- La date de publication.
- Les obligations identifiées.
- Les acteurs concernés.
- Les échéances.
- Le domaine concerné (IABD ou GL).
- Le statut de validation humaine.

#### 8.3. Base de connaissances

Une base documentaire organisée dans Obsidian contenant les informations réglementaires retenues, les analyses et les références utiles.

#### 8.4. Espace de publication

Un espace Notion permettant de consulter les informations validées, les synthèses et les rapports de veille.

#### 8.5. Système de notification

Un mécanisme de notification Telegram permettant d'informer les membres de l'équipe des nouvelles informations pertinentes et des échéances importantes.

#### 8.6. Rapports de veille

Des synthèses et rapports périodiques présentant :
- Les nouvelles évolutions réglementaires.
- Les obligations identifiées.
- Les composants du projet concernés.
- Les actions de mise en conformité proposées.
- Les échéances à respecter.

#### 8.7. Documentation technique et utilisateur

Une documentation présentant :
- L'architecture générale du système.
- La configuration des outils.
- Le fonctionnement des workflows.
- Les procédures d'utilisation.
- Les limites connues du système.

#### 8.8. Dépôt GitHub

Un dépôt GitHub contenant le code, les workflows exportés, les fichiers de documentation et les éléments nécessaires à la reproduction du projet, sans informations confidentielles.

### 9. Critères de réussite et de validation

Le projet sera considéré comme fonctionnel lorsque les critères suivants seront satisfaits :

#### 9.1. Collecte des informations

- Le système est capable de récupérer des informations depuis plusieurs sources réglementaires.
- Les informations collectées comportent leurs références et leurs liens vers les sources.
- Les doublons et les contenus non pertinents sont correctement filtrés.

#### 9.2. Analyse et classification

- OpenRouter permet de transmettre les informations à un modèle d'intelligence artificielle.
- Les informations sont classées selon les domaines IABD et GL.
- Les obligations, les acteurs concernés et les échéances sont extraits lorsque les textes fournissent ces éléments.
- Les résultats restent vérifiables à partir des sources réglementaires.

#### 9.3. Enregistrement et qualification

- Les informations sont correctement enregistrées dans Google Sheets.
- Un membre de l'équipe peut examiner et qualifier les informations.
- Les décisions de validation sont conservées.

#### 9.4. Automatisation des traitements

- Une information retenue déclenche immédiatement les traitements prévus.
- Les informations validées peuvent être exploitées dans Obsidian et publiées dans Notion.
- Les notifications Telegram sont transmises aux destinataires prévus.
- Une synthèse et un rapport hebdomadaires peuvent être produits.

#### 9.5. Identification des obligations de conformité

- Le système permet d'identifier les obligations potentiellement applicables à un projet.
- Les composants concernés sont identifiés : modèles, données, traitements et applications.
- Les actions de mise en conformité et les échéances sont présentées lorsqu'elles peuvent être établies à partir des textes et du contexte du projet.
- Les conclusions importantes font l'objet d'une validation humaine.

#### 9.6. Documentation et collaboration

- Les documents techniques et utilisateurs sont disponibles.
- Les workflows et les fichiers du projet sont conservés dans le dépôt GitHub.
- Les sept membres de l'équipe peuvent contribuer au projet selon les règles de collaboration définies.

### 10. Contraintes, limites et risques du projet

#### 10.1. Contraintes techniques

Le développement du système devra tenir compte des contraintes suivantes :

- La disponibilité des sites et des flux utilisés pour la collecte des informations.
- La compatibilité entre n8n et les différents services externes.
- Les limites d'utilisation et les coûts éventuels des API.
- La disponibilité des modèles d'intelligence artificielle via OpenRouter.
- La nécessité de maintenir les connexions entre les différents outils.

#### 10.2. Contraintes réglementaires

Le système devra tenir compte de la diversité des réglementations africaines et européennes.

L'applicabilité d'un texte dépendra notamment du pays concerné, de la nature du projet, des activités exercées et du rôle de l'organisation.

Une attention particulière devra être accordée à la fiabilité des sources officielles et à la vérification des dates d'entrée en vigueur et d'application des textes.

#### 10.3. Limites du système

Le système présente les limites suivantes :

- Certaines sources réglementaires peuvent ne pas proposer de flux automatisés.
- L'intelligence artificielle peut produire des erreurs d'analyse ou d'interprétation.
- Certaines obligations nécessitent une expertise juridique pour être correctement interprétées.
- Le système ne peut pas garantir à lui seul la conformité juridique d'un projet.
- Les résultats dépendent de la qualité et de l'actualité des informations disponibles.

#### 10.4. Risques et mesures préventives

**Risque 1 : Informations incorrectes ou incomplètes**

Mesure préventive : privilégier les sources officielles et vérifier les références des informations collectées.

**Risque 2 : Erreurs de classification par l'intelligence artificielle**

Mesure préventive : prévoir une qualification humaine avant toute exploitation importante des résultats.

**Risque 3 : Indisponibilité d'un service externe**

Mesure préventive : mettre en place une gestion des erreurs et des mécanismes de nouvelle tentative.

**Risque 4 : Exposition des identifiants et clés API**

Mesure préventive : utiliser des mécanismes de stockage sécurisés et exclure les secrets du dépôt GitHub.

**Risque 5 : Mauvaise interprétation des obligations réglementaires**

Mesure préventive : conserver les références précises aux textes et faire vérifier les conclusions importantes par une personne compétente.

#### 10.5. Gestion des évolutions

Le système devra pouvoir évoluer afin d'intégrer de nouvelles réglementations, de nouvelles sources institutionnelles et de nouveaux modèles d'intelligence artificielle, sans nécessiter une reconstruction complète de l'architecture.