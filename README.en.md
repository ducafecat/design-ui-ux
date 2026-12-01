# Design UI UX — AI Agent Skill for HTML + Tailwind Prototypes

English | [简体中文](README.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

A UI/UX design skill for coding agents. Pick a reference, settle on a style, and turn your requirements into an HTML + Tailwind prototype you can open in a browser.

[Cat’s Flutter video tutorials](https://ducafecat.com/)

[Flutter packages](https://flutter.ducafecat.com/)

## Skills

| Skill | What it does |
| --- | --- |
| design-ui-ux | Create UI prototypes |
| design-styles | Annotate designs and document styles and components |

## Installation

Run this from your project folder:

```bash
npx skills add ducafecat/design-ui-ux
```

## How to use

### 1. Find design references

Describe what you want to build, who will use it, and which screens you need. If you have a product requirements document (PRD), include its path.

```text
$design-ui-ux Design a mobile UI for the Xiaohongshu app

Reference
docs/prd.md
```

![Design reference search results](images/1795618228981.png)

![Reference selection preview](images/1796079323447.png)

### 2. Choose a design direction

Open `design/preview.html`

![Choose a design direction](images/1796079456735.png)

Pick a reference you like. If none fit, ask for another set.

Prompt

```text
1
```

### 3. Choose a visual style

![Visual styles](images/1796079615482.png)

In this example, I asked for a homepage in every style to compare them side by side.

Prompt

```text
Create a homepage for each option from 1 to 15 and show them side by side
```

![Side-by-side homepage comparison](images/1796079669170.png)

Open `design/homepage-comparison.html`

![Discover homepage style comparison](images/1796079761356.png)

Choose the style you want.

Prompt

```text
2
```

![Choose a color palette](images/1796080505795.png)

Prompt

```text
5
```

### 4. Create the prototype

Choose the interaction animations.

![Interaction animation options](images/1796080629993.png)

Prompt

```text
Build it now with the recommended settings
```

![Build the prototype](images/1796080673142.png)

Open `design/index.html`

![Prototype](images/1796080739909.png)

### 5. Export design documentation

Prompt

```text
$design-styles
```

Output files

| File | Description |
| --- | --- |
| `design/screen.html` | Annotated overview of all screens |
| `design-styles/annotation-notes.md` | Design annotation notes |
| `design-styles/style-spec.html` | Colors, fonts, corner radii, spacing, and borders |
| `design-styles/component-spec.html` | Buttons, text, inputs, forms, and cards |

Screen overview

Open `design/screen.html`

![Screen overview](images/1796081243506.png)

Style guide

Open `design-styles/style-spec.html`

![Style guide](images/1796081277034.png)

Component documentation

Open `design-styles/component-spec.html`

![Component documentation](images/1796081299324.png)

## Requirements

- **Installation:** Node.js 22.20 or later, with npm / npx. You won’t need Node.js to view the finished HTML.
- **Local search:** Python 3, with no extra packages. Without it, the skill can still follow the design guidelines, but can’t search the local data.
- **Browser:** Screenshot capture and local HTML preview support. The default is Ego Lite; set up the `ego-browser` skill separately. Other browsers can be used as described in the skill instructions.
- **Tailwind:** Compile the styles before delivery. The finished HTML should open without Node.js, a CDN, or a build step.

## Feedback and license

Found a bug? Open a [GitHub Issue](https://github.com/ducafecat/design-ui-ux/issues) with steps to reproduce it. For sensitive reports, follow [SECURITY.md](SECURITY.md). See [CONTRIBUTING.md](CONTRIBUTING.md) to contribute and [CHANGELOG.md](CHANGELOG.md) for changes.

This project is licensed under the [MIT License](LICENSE). Third-party code, data, fonts, images, and other assets remain subject to their respective licenses. See [NOTICE.md](NOTICE.md) for upstream attribution and source records.
