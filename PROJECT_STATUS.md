# Kling Trading – verbindlicher Projektstatus
Stand: 2026-12-16. Quelle: Repository auf main, bestehende Projektentscheidungen und GitHub Actions. **Code vorhanden** ist nicht automatisch **live verifiziert**.

## Ziel und Rahmen
Deutschsprachiges Prop-Trading-Informations- und Affiliateportal https://www.kling-trading.de/. Prioritäten: korrekte Anbieterinformationen, hilfreicher Vergleich, organischer Google-Traffic, transparente Affiliate-Conversions. Bestehende Wix-Seite weiterentwickeln; **keine zweite Wix-Seite anlegen**.

## Bereits umgesetzt / nicht erneut als neue Idee vorschlagen
- Design und Grundstruktur in den vergangenen Projektarbeiten umfassend überarbeitet.
- Anbieter- und Kontomodellvergleich **bereits vorhanden**: Filter und Vergleich; laut Repository-Audit 6 Anbieter und 63 Kontomodelle. **Keinen zweiten Prop-Firm-Finder vorschlagen.**
- Anbieterprofile und strukturierte Konditionsdaten, u. a. Bulenox-Auszahlungsregeln.
- Wissens-/SEO-Inhalte zu Drawdown-Arten, Auszahlung und Konsistenzregeln sowie weitere bestehende Seiten.
- Sitemap, Canonical-/OG-Prüfungen, interne Verlinkungen und Search-Console-Indexierung bereits wiederholt bearbeitet. **Keine pauschalen Komplettprüfungen ohne konkreten Anlass.**
- GitHub Actions Build/Check und SEO-/Provider-Audit vorhanden.
- Laufende Überwachung von Anbieterbedingungen und Rabattaktionen über separate Automationen eingerichtet (nicht mit Website-Deploy gleichsetzen).

## Technischer Stand (nachgewiesen im Repository)
- Repository: martkling6/kling-trading-website, Branch main; Astro 5, Wix CLI.
- `npm run build` führt Astro-Build und `scripts/audit-site.mjs` aus.
- `public/sitemap.xml` enthält nach Ergänzung **27 URLs einschließlich Startseite** (Stand 2026-12-16); Wix veröffentlicht live eine **Sitemap-Indexdatei** `/sitemap.xml`, die auf `/pages-sitemap.xml` verweist; der neue Artikel ist dort nachweisbar.
- `wix.config.json` enthält eine CLI-Projekt-Site-ID; die Wix-Connector-Ansicht der veröffentlichten Website meldet eine andere ID. Ursache **ungeklärt**; IDs nicht eigenmächtig ersetzen.
- GitHub Actions `publish-wix.yml`: Release **bewusst pausiert**, weil API-Key-Login erfolgreich ist, aber `wix release` mit Wix-404 'site not found' scheitert. `diagnose-wix.yml` erfolgreich, bestätigt Login als 'KlingTrading', **nicht** Projektzugriff.
- Codespaces: interaktives `npx wix whoami` meldete m.kling91@icloud.com; Veröffentlichung laut Nutzer über Codespaces funktionierend. Kein automatischer Live-Deploy freigegeben.
- Wix-Connector: eine veröffentlichte Website Kling Trading, https://www.kling-trading.de/.

## Offene Arbeit / Prioritäten
1. **GSC-Leistungsanalyse abgeschlossen (2026-12-16):** Bereinigte Daten bis 2026-12-10 in `docs/SEO_GSC_2026-12-16.md`. SEO-Metadaten für 4PropTrader, NextPropTrader und Trailing Drawdown **im Code geändert** (Issue #5; Detail: `docs/SEO_SNIPPETS_2026-12-16.md`). **GitHub-CI-Build, TypeScript und SEO-Snippet-Audit erfolgreich** ([Actions-Lauf #49876346330](https://github.com/martkling6/kling-trading-website/actions/runs/49876346330)). **Am 16.12.2026 per Codespaces veröffentlicht und alle drei Live-Snippets extern erfolgreich verifiziert** ([Actions-Lauf #49881407486](https://github.com/martkling6/kling-trading-website/actions/runs/49881407486)); GSC-Wirkungsmessung für ca. 19.01.2027 vorgesehen, Issue #5 bleibt offen. Zusätzliche ChatGPT-Automation konnte wegen bestehendem Limit von fünf aktiven Aufgaben nicht angelegt werden. Performance nach Veröffentlichung mit finalisierten 28-Tage-GSC-Daten nachmessen. Keine neue Seite ohne begründete Suchintention.
2. **Affiliate-Conversion-Messung (Issue #2):** Wix Analytics „Button-Klicks“ vom Nutzer aktiviert. **Microsoft Clarity über Wix installiert und am 16.12.2026 auf drei veröffentlichten Headless-Seiten per Chrome-Netzwerktest nachgewiesen** ([Actions #49886279970](https://github.com/martkling6/kling-trading-website/actions/runs/49886279970)); wird zur Laufzeit über Wix geladen, zusätzliche GitHub-Installation wäre doppelt. Noch offen: Consent-Signale/Datenschutz und tatsächliche Sichtbarkeit der Sessions im Clarity-Dashboard sowie Anbieter-Klickauswertung im Wix-Bericht. Keine Änderung an Live-Website oder Anbieterlinks.
3. **Wix GitHub Actions Release:** Projekt-/Site-Zuordnung und API-Key-Zugriff isoliert diagnostizieren; keine Änderungen an Live-Site oder IDs ohne Nachweis.
4. **Drei SEO-Blogartikel fertig (Issue #4, 16.12.2026):** Recherche und Dublettenabgleich abgeschlossen. **Artikel 1 „Funded Account“ am 16.12.2026 per Codespaces vom Nutzer veröffentlicht und per Live-Prüfung mit 18/18 Checks bestätigt** (`https://www.kling-trading.de/funded-account.html`, HTTP 200, SEO-Metadaten, Canonical, Article JSON-LD, 2 SVGs, CSS, Blog-/Wissen-/Vergleichslinks und Wix `pages-sitemap.xml`). Nachweis: [Actions #49917706535](https://github.com/martkling6/kling-trading-website/actions/runs/49917706535). Google Search Console meldet am 16.12.2026 nach erfolgreichem Mobil-Crawl **„Gecrawlt – zurzeit nicht indexiert“** (Crawl: 22:20:27 UTC; Abruf erfolgreich; robots/indexing erlaubt; Google- und Nutzer-Canonical identisch). Das ist kurz nach Veröffentlichung noch kein technischer Fehlernachweis; Indexierung weiterhin offen. Artikel 2 „Prop Trading ohne Challenge“ und 3 „Futures Prop Firm“ sind als vollständige **isolierte HTML-Entwürfe** unter `content/blog-drafts/` gespeichert und weder im Build noch in der Sitemap. Alle drei mit jeweils zwei selbst erstellten responsive SVG-Grafiken, Quellen, Meta-Tags, FAQ, sinnvollen internen Links und SEO-Strukturdaten. Build/SEO-/Provider-/Editorial-Audit inkl. `npm run check` **erfolgreich** ([Run #49914488089](https://github.com/martkling6/kling-trading-website/actions/runs/49914488089)); erster Artikel im lokalen Browser auf Desktop und Mobile ohne JS-Fehler und horizontales Dokument-Overflow geprüft. Der erste Artikel ist bereits live verifiziert; Artikel 2/3 werden **erst nach gesonderter Nutzerfreigabe** publiziert. Checkliste: `docs/BLOG_SERIE_FUNDED_2026-12-16.md`.

5. **Kontextuelle interne SEO-Verlinkung & Earned Backlinks (Issue #6, 16.12.2026):** Auf Basis der vorhandenen GSC-Daten 7 sinnvolle neue Kontextlinks in 5 bestehenden Seiten **nur im GitHub-Code** ergänzt, mit Fokus auf Funded-Account-Ratgeber, Drawdown-Modelle und bestehenden Anbietervergleich. Alte TopstepX-Rabattnennung eindeutig als historische Information gekennzeichnet. Build/SEO-/Link-Audit erfolgreich ([Actions #49921668856](https://github.com/martkling6/kling-trading-website/actions/runs/49921668856)). **Noch nicht über Wix neu veröffentlicht**. OpenSEO fand im eigenen Backlink-Index derzeit keine Referrer (unvollständige Datenabdeckung möglich). Drei seriöse, thematisch passende mögliche redaktionelle Kontaktstellen recherchiert; keine Outreach-Nachrichten versandt und keine Links versprochen. Bericht: `docs/SEO_INTERNE_LINKS_BACKLINKS_2026-12-16.md`.

6. **Externe Erwähnungen / Trading-Treff-Outreach (Issue #6, 16.12.2026):** Erste gezielte Kontaktaufnahme an offizielle Redaktion `info@trading-treff.de` **tatsächlich über iCloud versandt** (Status `submitted`, Kopie in Gesendet); nur sachlichen Gastbeitrag zu Futures-Kontraktgrößen und Drawdown angeboten, **kein Linkkauf / kein versprochener Backlink**. Eigenständiger, mit KI-Unterstützung erstellter Fachentwurf unter `docs/outreach/trading-treff-gastbeitrag-drawdown-entwurf-2026-12-16.md`; bedarf redaktioneller und fachlicher Freigabe. **Antwort ausstehend**; keine neue Live-Webseite-Veröffentlichung.

7. **„Über mich“-Seite (Issue #7, 17.12.2026):** Nutzer hat die persönliche dunkle Vorschau ausdrücklich zur Veröffentlichung freigegeben. Quellseite `src/legacy/ueber-mich.html` plus `public/about.css` auf GitHub main fertig; Betreiberperson und redaktionelles Vorgehen sowie Affiliate-Transparenz erklärt. In Sitemap (nun 28 URLs), Navigation und Footer aller bekannten veröffentlichten Quellseiten verlinkt; gezielte About-/SEO-/Navigationsprüfung im Build ergänzt. **Astro-Check, Build und Audits erfolgreich** ([Actions #50014208272](https://github.com/martkling6/kling-trading-website/actions/runs/50014208272)). **Noch nicht über Wix live veröffentlicht**, da automatischer Release blockiert und Nutzer bisherigen Codespaces-Workflow bevorzugt. Manueller Befehl: `git pull origin main && npm run build && npx wix release`; nach Bestätigung echte URL `https://www.kling-trading.de/ueber-mich.html` prüfen. Unveröffentlichte Blogartikel weiterhin unangetastet.

## Statusdefinition
- **Idee**: nur diskutiert.
- **Geplant**: dokumentiert, nicht umgesetzt.
- **Im Code umgesetzt**: im Repository nachgewiesen.
- **Build geprüft**: CI/Build erfolgreich.
- **Live veröffentlicht**: Deployment bestätigt.
- **Live verifiziert**: konkrete URL/Funktion geprüft.
- **Blockiert**: Ursache und nächster Schritt dokumentiert.

## Verbindliche Fortsetzung
Vor jeder Empfehlung `PROJECT_STATUS.md`, `AGENTS.md`, offene GitHub Issues und betroffene Quelldateien lesen. Keine abgeschlossenen Funktionen erneut als neu vorschlagen. Nach jeder Arbeit Status/Issue/Changelog aktualisieren. Nicht stillschweigend 'live' behaupten.
