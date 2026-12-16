# Snippet-Optimierung – 4PropTrader, NextPropTrader und Trailing Drawdown
Datum: 2026-12-16 · Status: **Im GitHub-Code umgesetzt, durch Nutzer über Codespaces veröffentlicht und unabhängig per GitHub Actions an allen drei Live-URLs verifiziert (16.12.2026).**
Datenbasis: `docs/SEO_GSC_2026-12-16.md` (Google Search Console; 13.09.–10.12.2026; 11.–13.12.2026 ausgeschlossen).

## Was geändert wurde
Ausschließlich `<title>`, `<meta name="description">`, `og:title` und `og:description` in den drei vorhandenen Legacy-HTML-Quellen. Der generische Astro-Route-Builder `src/pages/[...slug].astro` importiert diese Quellen und setzt die Canonical/OG-URLs für die gerenderten `.html`-Routen.
Keine neuen Seiten. Keine Änderungen an H1, Artikeltext, Kontomodellen, Preisen, Affiliate-Links, Wix-IDs, Sitemap, robots-Direktiven oder Deployment.

### 4PropTrader
Quelle: `src/legacy/4proptrader.html`
- **SEO-Titel:** 4PropTrader Erfahrungen: Regeln & Kosten | Kling Trading
- **Meta-Beschreibung:** 4PropTrader im Überblick: Futures- und CFD-Challenges, Preise, EOD-Drawdown und Auszahlungsregeln. Chancen und Nachteile verständlich erklärt.
- **Absicht:** Klickpotenzial für die bestehenden Brand-/Erfahrungs-Suchanfragen testen.
- **Referenz bis 10.12.:** 2.449 Impressionen, 6 Klicks, CTR 0,24 %, Ø-Position 6,7.
- **Begründung zur Jahreszahl:** Kein `2027`-Claim ohne geprüfte Jahreskonditionen; H1 und inhaltlicher Stand bleiben unverändert.

### NextPropTrader
Quelle: `src/legacy/nextproptrader.html`
- **SEO-Titel:** NextPropTrader seriös? Erfahrungen & Auszahlungen | Kling Trading
- **Meta-Beschreibung:** Wie seriös ist NextPropTrader? Wir erklären Challenge-Kosten, Drawdown, Funded-Gebühren, Auszahlungen und wichtige Regeln – mit Chancen und Risiken.
- **Absicht:** Das bereits erfolgreiche Keyword `nextproptrader seriös` gezielter ansprechen, ohne ein Urteil oder ungeprüfte Garantien zu behaupten.
- **Referenz bis 10.12.:** 1.279 Impressionen, 43 Klicks, CTR 3,36 %, Ø-Position 11,7.

### Trailing Drawdown
Quelle: `src/legacy/post-der-trailing-drawdown.html`
- **SEO-Titel:** Trailing Drawdown erklärt: EOD vs. Intraday | Kling Trading
- **Meta-Beschreibung:** Trailing Drawdown im Prop Trading verstehen: So unterscheiden sich Intraday- und End-of-Day-(EOD)-Drawdown. Mit Beispielen zur nachlaufenden Verlustgrenze.
- **Absicht:** Suchintention `trailing drawdown` / `eod trailing drawdown` explizit abdecken; unvollständiges bisheriges Snippet ersetzen.
- **Referenz bis 10.12.:** 482 Impressionen, 0 Klicks, Ø-Position 15,0.

## Qualitätssicherung
- Geänderte Felder: 4 pro Seite; weitere sichtbare Artikelinhalte unverändert.
- Ergänzt: gezielte Regressionschecks der drei **gebauten** Zielseiten in `scripts/audit-site.mjs`: genau ein Titel, eine Beschreibung, je ein OG-Titel und eine OG-Beschreibung, Keywords/Längen, Beschreibungsgleichheit und index,follow.
- Relevante Builds: `npm run check` und `npm run build` im GitHub Actions Workflow `build.yml`.
- **Live veröffentlicht und verifiziert:** GitHub-Actions-Lauf [#49881407486](https://github.com/martkling6/kling-trading-website/actions/runs/49881407486) hat alle drei URLs mit HTTP 200 abgerufen. SEO-Titel, Meta-Description, OG-Titel und OG-Description stimmen auf allen drei Seiten exakt mit der vorbereiteten Version überein. Kein zusätzlicher Wix-Release ausgelöst.

## Nach Veröffentlichung (Wirkung noch nicht nachgewiesen)
1. **Erledigt (16.12.):** Live-Metadaten an den drei tatsächlichen URLs extern geprüft; Google-Indexierungsstand und tatsächliche SERP-Darstellung weiterhin separat zu beurteilen.
2. Nach ungefähr 28 Tagen **finalisierten** GSC-Daten die gleichen Seitensuchanfragen und Landingpages gegen den bereinigten Ausgangswert vergleichen.
3. Klicks, Impressionen, CTR und durchschnittliche Position betrachten; Änderungen im Query-Mix/Brand-Navigationsverhalten berücksichtigen.
4. Eine CTR-Steigerung ist nicht garantiert; Google darf Titel/Snippet aus dem Seiteninhalt generieren oder umschreiben. Eigene Suchklicks lassen sich in der GSC-Auswertung nicht nutzergenau ausfiltern.
5. **Konkreter Nachmesstermin:** ca. 19.01.2027, mit finalisierten GSC-Daten für 17.12.2026–13.01.2027 versus 13.11.2026–10.12.2026 (je 28 Tage). Zusätzliche ChatGPT-Aufgabe konnte wegen des Limits von fünf aktiven geplanten Aufgaben nicht erstellt werden; Issue #5 bleibt als Wiedervorlage offen.

Offizielle Referenz: Google Search Central zu Title Links und Meta Descriptions (https://developers.google.com/search/docs/appearance/title-link und https://developers.google.com/search/docs/appearance/snippet).
