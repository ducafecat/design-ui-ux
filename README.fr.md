# Design UI UX — AI Agent Skill for HTML + Tailwind Prototypes

[English](README.en.md) | [简体中文](README.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | Français | [Deutsch](README.de.md)

Une compétence de design UI/UX pour les assistants de programmation. Choisissez une référence et un style, puis passez de vos besoins à un prototype HTML + Tailwind à ouvrir dans le navigateur.

[Tutoriels vidéo Flutter de Cat](https://ducafecat.com/)

[Packages Flutter](https://flutter.ducafecat.com/)

## Skills

| Compétence | Description |
| --- | --- |
| design-ui-ux | Créer des prototypes d’interface |
| design-styles | Annoter les maquettes et documenter les styles et composants |

## Installation

Lancez cette commande depuis le dossier du projet :

```bash
npx skills add ducafecat/design-ui-ux
```

## Utilisation

### 1. Rechercher des références visuelles

Décrivez ce que vous voulez créer, à qui le produit s’adresse et quels écrans sont nécessaires. Si vous avez un document d’exigences produit (PRD), indiquez son chemin.

```text
$design-ui-ux Conçois une interface mobile pour l’application Xiaohongshu

Référence
docs/prd.md
```

![Résultats de la recherche de références](images/1795618228981.png)

![Aperçu des références](images/1796079323447.png)

### 2. Choisir une direction visuelle

Ouvrez `design/preview.html`

![Choix de la direction visuelle](images/1796079456735.png)

Choisissez une référence qui vous plaît. Si aucune ne convient, demandez une nouvelle série de propositions.

Consigne

```text
1
```

### 3. Choisir un style visuel

![Styles visuels](images/1796079615482.png)

Dans cet exemple, j’ai demandé un écran d’accueil pour chaque style afin de les comparer côte à côte.

Consigne

```text
Crée un écran d’accueil pour chacune des options de 1 à 15 et affiche-les côte à côte
```

![Comparaison des écrans d’accueil](images/1796079669170.png)

Ouvrez `design/homepage-comparison.html`

![Comparaison des styles de l’écran d’accueil Découvrir](images/1796079761356.png)

Choisissez le style voulu.

Consigne

```text
2
```

![Choix de la palette de couleurs](images/1796080505795.png)

Consigne

```text
5
```

### 4. Créer le prototype

Choisissez les animations d’interaction.

![Options d’animation des interactions](images/1796080629993.png)

Consigne

```text
Crée directement le prototype avec les réglages recommandés
```

![Création du prototype](images/1796080673142.png)

Ouvrez `design/index.html`

![Prototype](images/1796080739909.png)

### 5. Exporter la documentation de conception

Consigne

```text
$design-styles
```

Fichiers générés

| Fichier | Description |
| --- | --- |
| `design/screen.html` | Vue d’ensemble des écrans avec annotations |
| `design-styles/annotation-notes.md` | Notes d’annotation de la maquette |
| `design-styles/style-spec.html` | Couleurs, polices, rayons d’arrondi, espacements et bordures |
| `design-styles/component-spec.html` | Boutons, textes, champs de saisie, formulaires et cartes |

Vue d’ensemble des écrans

Ouvrez `design/screen.html`

![Vue d’ensemble des écrans](images/1796081243506.png)

Guide de styles

Ouvrez `design-styles/style-spec.html`

![Guide de styles](images/1796081277034.png)

Documentation des composants

Ouvrez `design-styles/component-spec.html`

![Documentation des composants](images/1796081299324.png)

## Prérequis

- L’installation nécessite Node.js 22.20 ou ultérieur ainsi que npm / npx. Les pages HTML générées ne nécessitent pas Node.js.
- La recherche locale nécessite Python 3, sans paquet tiers. Sans Python, vous pouvez suivre les consignes de design pour créer des pages, mais la recherche locale est indisponible.
- La recherche de références et la vérification des pages nécessitent un navigateur prenant en charge les captures d’écran et la prévisualisation de fichiers HTML locaux. Ego Lite est utilisé par défaut et nécessite de configurer séparément la compétence `ego-browser`. Un autre navigateur peut être utilisé selon les instructions de la compétence.
- Tailwind doit être compilé pendant le développement. Compilez-le avant livraison afin que le HTML final s’ouvre sans Node.js, CDN ni compilation à l’exécution.

## Retours et licence

Lisez [CONTRIBUTING.md](CONTRIBUTING.md) avant de proposer des améliorations. Consultez [CHANGELOG.md](CHANGELOG.md) pour l’historique et [SECURITY.md](SECURITY.md) pour les problèmes sensibles. Signalez les problèmes reproductibles dans [GitHub Issues](https://github.com/ducafecat/design-ui-ux/issues).

Ce projet est distribué sous [licence MIT](LICENSE). Le code, les données, les polices, les images et les autres ressources de tiers restent soumis à leurs licences respectives. Consultez [NOTICE.md](NOTICE.md) pour les crédits et les sources.
