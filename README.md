# Werkstatt Holzblume – Webseite

Blumen treffen Holz. Die Webseite der Werkstatt Holzblume in Mering, gebaut mit [Astro](https://astro.build) und veröffentlicht über GitHub Pages.

## Was wo liegt

| Pfad | Inhalt |
|---|---|
| `src/pages/index.astro` | Die ganze Seite: Texte, Design und Funktionen |
| `src/data/trauer.json` | Reiter „Trauer“: Stücke, Gruppen und Schleifentexte |
| `public/img/` | Fotos, Illustrationen und das Kranz-Video |
| `tools/illustrationen.py` | Erzeugt die SVG-Illustrationen neu |
| `.github/workflows/deploy.yml` | Veröffentlicht die Seite automatisch bei jedem Push auf `main` |

## Häufige Änderungen

- **Strauß der Woche:** In `index.astro` nach `Wildblau` suchen, Name, Text und Preis ändern und das Foto als `public/img/strauss.jpg` ersetzen.
- **Trauer-Bibliothek:** In `src/data/trauer.json` ein Stück ergänzen oder ändern. Für ein echtes Foto das Bild nach `public/img/trauer/` legen, bei `bild` eintragen, `alt` anpassen und `illustration` auf `false` setzen. Der Preis steht bei `preis`, z. B. `"ab 120 €"`.
- **Trauergalerie, Fotos fertiger Arbeiten:** Foto verkleinert und ohne Standortdaten nach `public/img/trauer/` legen und in `src/data/trauer.json` unter `arbeiten` eintragen: `{ "bild": "trauer/foto1.jpg", "titel": "Kranz in Weiß", "gruppe": "Kränze & Herzen", "alt": "Bildbeschreibung" }`. Dazu gehört immer eine kleine Fassung für die Übersicht (etwa 560 px breit) mit der Endung `-k`, z. B. `foto1-k.jpg`. Keine Namen von Verstorbenen zeigen.
- **Hochzeitsseite:** Kapitel, Texte und Fotos stehen in `src/data/hochzeit.json`, das erste Foto eines Kapitels erscheint groß. Fotos nach `public/img/hochzeit/` legen, dazu eine kleine Fassung mit `-k`. Jeder Bildtitel darf nur einmal vorkommen. Keine Namen von Brautpaaren zeigen.
- **Belegte Abhol-Slots sperren:** In `index.astro` die Liste `BLOCKED` ergänzen, z. B. `"2026-12-14 12:30"`.
- **Kopfbild der Startseite:** `public/img/wiese.webp` ersetzen (ganzjährig; die übrigen Seiten zeigen das Jahreszeitenbild).
- **Abholzeiten:** Holzschild (`Dienstag`, `Donnerstag`) und im Bestell-Assistenten `HOURS` anpassen, dazu die Texte mit „Dienstag oder Donnerstag“ bzw. „Di oder Do“. Feiertage unter `CLOSED` eintragen.
- **Einmaliger Ausweichtermin:** Variable `EXTRA` (Datum) und der Hinweis mit `id="notice"`.

## Lokal ansehen

```bash
npm install
npm run dev
```

## Eigene Domain

Wenn `werkstatt-holzblume.de` auf die Seite zeigen soll: Datei `public/CNAME` mit dem Inhalt `werkstatt-holzblume.de` anlegen, unter Settings › Pages die Domain eintragen und beim Domain-Anbieter die DNS-Einträge für GitHub Pages setzen.

## Vor dem offiziellen Start offen

- Datenschutzerklärung fachlich prüfen lassen und anpassen, sobald ein neuer Dienst dazukommt
- AGB und Widerrufsbelehrung
- Datenschutzerklärung, AGB und Widerrufsbelehrung
- Echte Preise und Instagram-Link
