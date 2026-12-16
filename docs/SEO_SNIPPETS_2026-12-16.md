# Snippet-Optimierung – 4PropTrader, NextPropTrader und Trailing Drawdown
Datum: 2026-12-16 · Status: **Im GitHub-Code umgesetzt; Build/TypeScript/SEO-Snippet-Audit erfolgreich; bereit für manuelle Wix-Veröffentlichung**. Live-Publikation ausstehend.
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
- **Live nicht veröffentlicht.** Veröffentlichungsweg bleibt das manuelle, bereits funktionierende Codespaces-Verfahren.

## Nach Veröffentlichung (nicht vorab als Ergebnis werten)
1. Live-Metadaten an den drei tatsächlichen Seiten-URLs prüfen (und Google-Indexierungsstand ggf. separat prüfen).
2. Nach ungefähr 28 Tagen **finalisierten** GSC-Daten die gleichen Seitensuchanfragen und Landingpages gegen den bereinigten Ausgangswert vergleichen.
3. Klicks, Impressionen, CTR und durchschnittliche Position betrachten; Änderungen im Query-Mix/Brand-Navigationsverhalten berücksichtigen.
4. Eine CTR-Steigerung ist nicht garantiert; Google darf Titel/Snippet aus dem Seiteninhalt generieren oder umschreiben. Eigene Suchklicks lassen sich in der GSC-Auswertung nicht nutzergenau ausfiltern.

Offizielle Referenz: Google Search Central zu Title Links und Meta Descriptions (https://developers.google.com/search/docs/appearance/title-link und https://developers.google.com/search/docs/appearance/snippet).
