# Design UI UX — AI Agent Skill for HTML + Tailwind Prototypes

[English](README.en.md) | [简体中文](README.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | Deutsch

Ein UI/UX-Skill für Coding-Assistenten: Wähle eine Designvorlage und einen Stil. Daraus entsteht ein HTML + Tailwind-Prototyp, den du direkt im Browser öffnen kannst.

[Flutter-Videokurse von Cat](https://ducafecat.com/)

[Flutter-Pakete](https://flutter.ducafecat.com/)

## Skills

| Skill | Funktion |
| --- | --- |
| design-ui-ux | UI-Prototypen erstellen |
| design-styles | Entwürfe annotieren und Stile sowie Komponenten dokumentieren |

## Installation

Führe diesen Befehl im Projektordner aus:

```bash
npx skills add ducafecat/design-ui-ux
```

## Verwendung

### 1. Designreferenzen suchen

Beschreibe, was du erstellen möchtest, wer es nutzen soll und welche Ansichten du brauchst. Wenn du ein Produktanforderungsdokument (PRD) hast, gib den Pfad dazu an.

```text
$design-ui-ux Entwirf eine mobile Oberfläche für die Xiaohongshu-App

Referenz
docs/prd.md
```

![Ergebnisse der Referenzsuche](images/1795618228981.png)

![Vorschau der Referenzauswahl](images/1796079323447.png)

### 2. Designrichtung auswählen

Öffne `design/preview.html`

![Auswahl der Designrichtung](images/1796079456735.png)

Wähle eine passende Referenz. Falls dir keine zusagt, bitte um weitere Vorschläge.

Prompt

```text
1
```

### 3. Visuellen Stil auswählen

![Visuelle Stile](images/1796079615482.png)

Für dieses Beispiel habe ich pro Stil eine Startseite erstellen lassen, um die Entwürfe nebeneinander zu vergleichen.

Prompt

```text
Erstelle für jede der Optionen 1 bis 15 eine Startseite und zeige sie nebeneinander
```

![Startseiten im direkten Vergleich](images/1796079669170.png)

Öffne `design/homepage-comparison.html`

![Stilvergleich für die Startseite „Entdecken“](images/1796079761356.png)

Wähle den gewünschten Stil aus.

Prompt

```text
2
```

![Farbpalette auswählen](images/1796080505795.png)

Prompt

```text
5
```

### 4. Prototyp erstellen

Wähle die Animationen für die Interaktionen aus.

![Auswahl der Interaktionsanimationen](images/1796080629993.png)

Prompt

```text
Setze den Entwurf direkt mit den empfohlenen Einstellungen um
```

![Prototyp erstellen](images/1796080673142.png)

Öffne `design/index.html`

![Prototyp](images/1796080739909.png)

### 5. Designdokumentation exportieren

Prompt

```text
$design-styles
```

Ausgabedateien

| Datei | Beschreibung |
| --- | --- |
| `design/screen.html` | Übersicht aller Ansichten mit Anmerkungen |
| `design-styles/annotation-notes.md` | Gesammelte Anmerkungen zum Entwurf |
| `design-styles/style-spec.html` | Farben, Schriftarten, Eckenradien, Abstände und Rahmen |
| `design-styles/component-spec.html` | Schaltflächen, Texte, Eingabefelder, Formulare und Karten |

Übersicht der Ansichten

Öffne `design/screen.html`

![Übersicht der Ansichten](images/1796081243506.png)

Stilrichtlinien

Öffne `design-styles/style-spec.html`

![Stilrichtlinien](images/1796081277034.png)

Komponentendokumentation

Öffne `design-styles/component-spec.html`

![Komponentendokumentation](images/1796081299324.png)

## Voraussetzungen

- Die Installation benötigt Node.js 22.20 oder neuer sowie npm / npx. Die erzeugten HTML-Seiten benötigen kein Node.js.
- Die lokale Datensuche benötigt Python 3, aber keine Drittanbieterpakete. Ohne Python kannst du Seiten anhand der Designrichtlinien erstellen; die lokale Suche steht dann nicht zur Verfügung.
- Für Referenzsuche und Seitenprüfung brauchst du einen Browser mit Screenshots und Vorschau lokaler HTML-Dateien. Standard ist Ego Lite; der Skill `ego-browser` muss separat eingerichtet werden. Andere Browser sind gemäß den Skill-Anweisungen möglich.
- Tailwind muss während der Entwicklung kompiliert werden. Kompiliere es vor der Übergabe, damit die fertige HTML-Datei ohne Node.js, CDN oder Build zur Laufzeit geöffnet werden kann.

## Feedback und Lizenz

Lies vor Verbesserungsvorschlägen [CONTRIBUTING.md](CONTRIBUTING.md). Die Versionshistorie steht in [CHANGELOG.md](CHANGELOG.md), Hinweise zu vertraulichen Problemen in [SECURITY.md](SECURITY.md). Melde reproduzierbare Fehler über [GitHub Issues](https://github.com/ducafecat/design-ui-ux/issues).

Dieses Projekt steht unter der [MIT-Lizenz](LICENSE). Code, Daten, Schriftarten, Bilder und andere Inhalte Dritter unterliegen weiterhin ihren jeweiligen Lizenzen. Angaben zu den ursprünglichen Projekten und Quellen stehen in [NOTICE.md](NOTICE.md).
