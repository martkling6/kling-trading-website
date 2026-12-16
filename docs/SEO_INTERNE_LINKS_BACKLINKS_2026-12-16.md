# Kling Trading – interne Linkverbesserung & seriöse Backlink-Chancen

Stand: 16.12.2026 · Ziel: qualifizierten organischen Google-Traffic über vorhandene Seiten und thematisch relevante externe Empfehlungen stärken, ohne neue Seiten oder künstlichen Linkaufbau.

## 1. Ausgangsdaten, keine erfundenen Erfolge

- OpenSEO-Backlink-Daten für `kling-trading.de` inkl. Subdomains, Spamfilter eingeschaltet: **0 im Tool erfasste verweisende Domains / 0 Datensätze in der Einzelansicht**, während der aggregierte Summary-Response **null (unbekannt)** für einige Gesamtwerte anzeigt. **Das beweist nicht, dass im offenen Web tatsächlich keine Backlinks existieren**; es beschreibt nur die Datenbankabdeckung zum Abrufzeitpunkt.
- Ein ergänzender detaillierter Konkurrenz-Backlink-Abruf war wegen nicht ausreichender OpenSEO-Guthaben (22 verbleibend, angeforderte Abfrage ca. 36) **nicht möglich**; deswegen keine erfundenen „Backlink Gaps“ oder Konkurrenz-Kennzahlen.
- Search-Console-Performance bis **10.12.2026**, 11.–13.12. ausgeschlossen (`docs/SEO_GSC_2026-12-16.md`): NextPropTrader 1.279 Impressionen / 43 Klicks, 4PropTrader 2.449 / 6, älterer Trailing-Drawdown-Ratgeber 482 / 0 und TopstepX 1.144 / 0. Bei TopstepX nur 30 Impressionen im bereinigten 28-Tage-Fenster – das Langzeitvolumen ist nicht gleich der aktuellen Chance.
- Die frisch optimierten Snippets dieser Seiten vorerst **nicht nochmals ändern**; Effekte später getrennt in GSC messen.
- Der frisch veröffentlichte Funded-Account-Ratgeber hat inzwischen erfolgreichen Google-Crawl, aber noch keinen Indexeintrag; relevante interne Links helfen bei Navigation und Auffindbarkeit, sind keine Garantie für Indexierung oder Rankings.

## 2. Gezielt umgesetzte interne Verlinkungen (GitHub-Code, noch nicht als live verifiziert)

| Bestehende Quellseite | Passendes Linkziel | Zweck |
|---|---|---|
| `/was-ist-proptrading.html` | `/funded-account.html` | Von allgemeiner Einführung zum vertiefenden Funded-Account-Ratgeber |
| `/post/der-trailing-drawdown.html` | `/prop-trading-drawdown-arten.html` | Alter Blogbeitrag → aktueller, konkreter Rechenleitfaden |
| `/post/der-trailing-drawdown.html` | `/anbietervergleich2027.html` | Drawdown-Verständnis → Filter und Kontomodelle |
| `/post/topstepx-plattform.html` | `/funded-account.html` | Historischer Plattformbericht → geltende Grundbegriffe zu Evaluation/Simulation |
| `/post/topstepx-plattform.html` | `/anbietervergleich2027.html` | Plattforminteresse → bestehender aktueller Modellvergleich |
| `/nextproptrader.html` | `/funded-account.html` | Simulierte Funded-Phase erklärt, ohne Anbieterbedingungen zu duplizieren |
| `/4proptrader.html` | `/prop-trading-drawdown-arten.html` | EOD-Beispiel → unabhängige Drawdown-Modelle und Mathematik |

Details: nur neue Kontextabsätze oder ein bestehender Linkabsatz erweitert. **Keine** Änderung an SEO-Title/Meta, Produktdaten, Affiliate-Links, URL, Canonical oder Ausgangstexten. Auf dem alten TopstepX-Beitrag ist der Hinweis auf historisch datierte Coupon-/Plattforminformationen präzisiert, damit dort keine überholten Aktionen als heute gültig missverstanden werden.

Zusätzlich ergänzt: `scripts/audit-site.mjs` prüft bei jedem Build **genau diese sieben Links und deren veröffentlichte Ziel-Dateien**. Kein weiterer allgemeiner Website-Audit angelegt.

## 3. Externe Links – drei real existierende, thematisch passende mögliche Kontaktpunkte

> Dies sind **redaktionelle/Community-Kontaktmöglichkeiten**, keine gesicherten Backlink-Zusagen, keine gekauften Platzierungen und keine systematisch ermittelten Links von Konkurrenten.

### A. Trading-Treff – redaktionelle Fachartikel (Priorität 1)
- Website: https://trading-treff.de/ ; Ansprechpartnerseite: https://trading-treff.de/redaktion (verifizierte Redaktionsadresse dort: info@trading-treff.de).
- Geprüfte Passung: Trading, Derivate, Trader-Autorenschaft und redaktionell aufbereitete Wissensinhalte.
- Sinnvoller **inhaltlicher Aufhänger:** „Warum die nominelle Größe einer 50K-Futures-Challenge weniger aussagt als EOD-/Trailing-Drawdown und Micro-Kontraktwert“. Ein *eigenständig erstellter*, sachlicher Beitrag mit CME-Quellen wäre hilfreicher als ein Werbetext. Falls die Redaktion einen Link als Quelle für Rechenbeispiele setzen möchte, freiwillig und passend auf `/prop-trading-drawdown-arten.html` oder später den Futures-Ratgeber. **Keine Aussage, dass Gastbeiträge angenommen werden.**
- Nicht kaufen, keine Dofollow-Platzierung verlangen, keine keywordlastigen Linktexte vorgeben.

### B. PROP TRADER – persönlicher deutschsprachiger Futures-Prop-Blog (Priorität 2)
- Website: https://www.prop-trader.de/blog/ ; offizielle Kontaktinformation u. a. im Impressum https://www.prop-trader.de/impressum/.
- Passung: Anbieterregeln, Futures, Micros, Orderflow und Prop Trading werden dort bereits redaktionell behandelt.
- Möglicher Aufhänger: Austausch über **neutrale Rechenbeispiele** EOD vs Intraday/Drawdown beziehungsweise eine gegenseitige Quellenkritik. **Aber** möglicherweise ein direkt konkurrierendes Affiliate-Angebot; niedrige Erfolgswahrscheinlichkeit für freiwillige Verlinkung, vorab Passung und Interesse klären. Keine Linktausch-Vereinbarung.

### C. wallstreetONLINE – thematisch moderierte Finanzdiskussionen (Priorität 3, nur bei Sachbeitrag)
- Forumsübersicht: https://www.wallstreet-online.de/community/foren.html ; Hilfe: https://www.wallstreet-online.de/hilfe .
- Relevant: Diskussionen zu Futures, Risiko und Drawdown vorhanden.
- Nur wenn eine **echte konkrete Frage** auftaucht, mit eigener nachvollziehbarer Berechnung und verifizierbarer Quelle antworten. Externen Link **nur wenn als Quellenbeleg ausdrücklich sachlich hilfreich und nach Forenregeln zulässig** – keinesfalls Signaturspam, Linkdrop oder Massenposts. Daher kein planbares SEO-Linkziel.

**Google-Richtlinie:** Linkspam einschließlich bezahlter Links mit weitergegebenem Ranking-Signal, großflächiger Linktausch, Kommentar-/Forumslink-Spam ist problematisch: https://developers.google.com/search/docs/essentials/spam-policies .

## 4. Evidenzbasierte Empfehlung und Umsetzung

1. **CI-Ergebnis: bestanden.** 7 interne Kontextlinks durch GitHub Actions mit `npm run check`, `npm run build` und gezielten Link-Regressionsprüfungen erfolgreich überprüft ([Actions #49921668856](https://github.com/martkling6/kling-trading-website/actions/runs/49921668856)). Änderungen auf `main`; **noch kein Wix-Live-Release ausgelöst.** Beim nächsten ohnehin anstehenden Codespaces-Release können diese Links mit veröffentlicht werden; kein gesonderter Release nötig, wenn kein Zeitdruck.
2. **Als nächstes extern:** Nicht automatisch Mails an Dritte senden, sondern ein eigenständiges, nützliches Angebot entwickeln: ein belegtes Beispiel zum EOD-Drawdown mit Quellen und Micro-Kontraktwerten, ohne Rabattcodes oder Affiliate-CTAs. Dann **gezielt nur eine** passende Redaktion ansprechen und deren Entscheidung respektieren.
3. **Nach Veröffentlichung der internen Links:** Live-Linkpfade auf zwei ausgewählten Seiten überprüfen, Wix Release als bestätigt markieren, später die GSC-Impressionen, Klicks und Query-/Positionsverteilung beobachten; **keinen kausalen Rankinganstieg versprechen**.
4. **Später:** Backlink-Daten erneut stichprobenartig prüfen, wenn neue Nennungen/Kooperationen entstehen. Keine gekauften SEO-Links, irrelevanten Verzeichnisse, automatisch erzeugten Artikel oder Linktausch-Netzwerke.

## Grenzen

- Kein neuer Finder/Anbietervergleich und keine überarbeitete Sitemap nötig.
- Artikel 2 und 3 sind weiterhin unveröffentlicht; dorthin gibt es absichtlich keine öffentlichen Links.
- Backlinks sind Empfehlungen anderer Betreiber; Veröffentlichung oder Linksetzung liegt nicht in unserer Kontrolle.
