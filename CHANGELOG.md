# Kling Trading – Projektänderungsprotokoll

## 2026-12-30 – Neujahrsangebote 4PropTrader und NextPropTrader

- CLOSE88 (88 % auf Futures-Evaluationen, 30.12.–01.01.) und getrennt RESET70 auf ausgewählte Resets ergänzt. NXT-Neujahrsaktion (70 %, laut Anbieter bis 04.01.) mit TGF10-Beispiel und zeitgesteuerter Rückkehr zu regulären Konditionen. Offizielle Anbieterpreise und 50K-/100K-NXT-Checkout sowie 50K-4PropTrader-Checkout am 30.12. geprüft; bestehende Affiliate-Links, Modelle und übrige Anbieter unverändert. Wix-Release separat zu bestätigen.

## 2026-12-23 – News-Trading-Praxisratgeber

- Eigenständiger, indexierbarer Praxisratgeber zu News-Trading in Prop-Konten: maßgebliche Termine, FTMO-CFD-/The5ers-High-Stakes-/MFF-Regeln quellenbasiert abgegrenzt, fiktives Orderzeitfenster und MES-Slippage-Rechenbeispiel, persönliche Checkliste, drei originale SVG-Illustrationen. Interne Links aus Blog, Wissen und Wirtschaftskalender; Sitemap und Article-Metadaten ergänzt. Wix-Release separat zu bestätigen.

## 2026-12-23 – Cockpit-Button auf Börsenzeiten umgestellt

- Nur den zweiten Startseitenbutton auf die neue Seite Börsenzeiten & Feiertage umgestellt; übrige Cockpit-Elemente und Positionsgrößenrechner als eigenständiges Tool bleiben erhalten. Die neue Seite nutzt denselben automatisch gepflegten Börsenkalender; Kassasessions, Berliner Sommerzeit und CME-Quellenhinweis. Wix-Release separat.

## 2026-12-23 – Kalenderfilter nach Live-Prüfung korrigiert

- Tagescockpit und MES-Risikorechner live erfolgreich geprüft; Wirtschaftskalender-Filter scheiterte durch zu spät initialisierte Datumsvariable. Reihenfolge korrigiert, Tabelle erst nach vollständiger Erstellung ersetzt, versioniertes Skript v2 und DOM-Regressionstest ergänzt. Wix-Release separat.

## 2026-12-23 – Trading-Tagescockpit und Werkzeuge

- Startseitenillustration durch freigegebene responsive Cockpit-Karte ersetzt: Kassabörsen-Zeiten (Tokio, London, New York) in Berlin-Zeit inkl. Sommerzeit, Feiertage und verkürzte Sitzungen, geplante aktuelle Wirtschaftstermine und Prop-News-Regel-Check. Neue indexierbare, intern verlinkte Seiten Wirtschaftskalender und Positionsgrößenrechner samt Quellen, Risiken und Sitemap-Einträgen. Initial 110 ausgewählte amtliche Termine bis Ende 2027.
- Regelmäßiger eigenständiger GitHub-Datenabgleich (zweimal täglich) schreibt ausschließlich die validierte öffentliche Kalender-JSON-Datei, nicht Wix-Deploys oder Anbieterpreise; Browser lädt JSON aus dem öffentlichen Repository, statischer lokaler Ersatz und sichtbarer Quellenstand. Veraltete/fehlerhafte Quellen nicht als aktuell ausgeben. Wix-Release und erster planmäßiger Datenlauf separat prüfen.

## 2026-12-23 – ATAS-Partnerlinks ergänzt

- ATAS-Hauptseite, Demo und Schnellstart mit Martins bereitgestellter Partnerkennung im Verbindungsratgeber verlinkt; Hilfeartikel bleiben neutral. Werbehinweis und gesponserte Linkattribute ergänzt; der Web-Prototyp bleibt außen vor. Wix-Release separat zu bestätigen. Frühere Changelog-Einträge aus dem vollständigen Stand wiederhergestellt.

## 2026-12-22 – ATAS-Anleitung für NextPropTrader

- Anleitung für Rithmic und dxFeed Prop mit sechs eigenen, als Schema gekennzeichneten SVG-Bediengrafiken, nummerierten Einrichtungsschritten, Fehlerhilfe und Abschlusscheckliste; Sitemap-Eintrag und Links aus Wissen und NextPropTrader-Profil. Bestehenden Kling-Partnerlink für NextPropTrader transparent ergänzt. ATAS-Affiliate-Links am 23.12. ergänzt; Wix-Release separat zu bestätigen.

## 2026-12-22 – Versionierte Konditionsdaten

- Live-Auslieferung: 4PropTrader-JSON ohne Query lieferte weiterhin den alten Datenstand; ein Abruf mit neuem Query enthielt XMAS72. Profil und Vergleich zeigten deshalb noch reguläre Preise.
- Der Astro-Build versieht die eingebundenen Konditions-JSON-URLs mit einem SHA-256-Fingerprint der tatsächlichen öffentlichen Datei. Bei Datenänderung wechselt die URL automatisch; keine Preis-, Rabatt-, Link- oder Ablaufänderung. Build-Audit prüft Fingerprint gegen ausgelieferte Datei. Wix-Release und Live-Darstellung separat zu bestätigen.

## 2026-12-21 – 4PropTrader Weihnachtsaktion

- XMAS72: 72 % auf Futures-Evaluationen vom 21. bis 23. Dezember. Im öffentlichen Checkout bei 25K und 50K geprüft; Zahlungsmittel bestimmt die Abrechnungswährung. Keine Änderung der Aktivierungsgebühr oder des Affiliate-Links.
- Befristete Anzeige im Anbieterprofil und im Kontenvergleich; technische Abschaltung am 24.12. um 00:00 Uhr (Berlin), keine vom Anbieter bestätigte Uhrzeit. Wix-Veröffentlichung separat.

## 2026-12-20 – Canonicals für migrierte Artikel

- Für veröffentlichte Blogartikel werden ausschließlich die im Blog verlinkten flachen URLs in der Quell-Sitemap geführt. Historische Aliasrouten verweisen per Canonical und og:url auf die Primärseite. Die The5ers-Variante verweist auf das bestehende Profil unter `/th5ers.html`.
- Die bisher fehlerhafte 0DTE-Adresse mit Umlaut im Blogpfad leitet in Wix dauerhaft auf den erreichbaren Artikel um. Der Build prüft jetzt die Übereinstimmung von Canonicals und Quell-Sitemap für die Aliasgruppen.


Dieses Protokoll dokumentiert bestätigte Projektverwaltung und künftig umgesetzte Änderungen. Frühere Änderungen werden **nicht rückwirkend als einzeln verifiziert** ausgegeben; Git-Historie bleibt die technische Quelle.

## 2026-12-19 – NXT Weihnachtsaktion für alle sechs Kontogrößen
- Offizielle Kling-Partnerseite live kontrolliert: 10K 38,15 €, 25K 48,65 €, 50K 59,15 €, 100K 83,65 €, 150K 104,65 €, 250K 174,65 € (65 %, ohne Partnercode). Zusätzlich angezeigte TGF10-Preise separat in den Vergleichsdetails; nur 50K und 100K wurden am 18.12. im Checkout bestätigt.
- Alle sechs Aktionspreise in Vergleich und Profil, unveränderte automatische Abschaltung am 26.12. und MwSt.-Hinweis. Audit ergänzt; Wix-Veröffentlichung separat.

## 2026-12-18 – MFFU Rapid EOD 50k: Basispreis und Tagesverlustlimit getrennt
- Partner-Checkout, Tradovate: ohne Tagesverlustlimit 137,50 $ (regulär 275 $), mit optionalem Limit von 1.000 $: 100 $ (regulär 200 $). 50 % öffentlicher Rabatt in beiden Bestellübersichten; kein zusätzlicher Rabatt durch KLING belegt.
- Profil, Vergleichsdaten und Preis-Audit korrigiert; andere Modelle, Partnerlink und übrige Bedingungen unverändert.

## 2026-12-18 – Befristete NextPropTrader-Weihnachtsaktion
- 65 % Weihnachtsrabatt als separate Aktion gepflegt. 50K (59,15 €) und 100K (83,65 €) im Partner-Checkout ohne Partnercode verifiziert; TGF10 wurde separat akzeptiert. Reset (35 €) und Bundle-Rabatt sind Anbieterangaben. Reguläre Preise, Affiliate-Ziel, Funded-Gebühr und Mehrwertsteuerhinweis bleiben unverändert.
- Aktion im Profil und Vergleich automatisch ausblenden; die Anbieter-Mail nennt für den 26.12. um 22 Uhr keine Zeitzone. Technische Abschaltung vorsorglich 18 Uhr UTC. Wix-Veröffentlichung separat.

## 2026-12-18 – Mehrwertsteuerhinweis im Kontenvergleich
- Preisbeträge (Einstieg, Rabatt, Zusatz- und Funded-Gebühren sowie Summen) einheitlich mit dezentem Sternchen versehen. Die kurze Fußnote direkt über den Kontokarten und unter der Direktvergleichstabelle weist auf möglicherweise hinzukommende Mehrwertsteuer und den maßgeblichen Checkout-Endpreis hin.
- Keine Änderung von Preisen, Währungen, Daten, Rabattberechnung, Affiliate-Links oder Leistungsbeträgen. Wix-Release separat zu bestätigen.

## 2026-12-18 – MFFU-Checkout abgeglichen
- Acht fehlende und fünf abweichende Preise in Vergleich, Daten und Profil korrigiert. 13 Preispaare aus vier Checkout-Ansichten ohne Zusatzoptionen. Signature separat. KLING löst keine zweite Rabattberechnung aus.
- Preisprüfung im Audit auf konkrete Plan-Größen-Paare umgestellt. Vergleichs-JavaScript mit simuliertem DOM sowie Profil- und Datenabgleich lokal getestet. Wix-Release separat.

## 2026-12-18 – MFFU-Freigabe und Integration in die Webseite
- Freigegebenes MFFU-Profil als indexierbare Route integriert; kanonische URL, Sitemap, interner Anbieter-/Startseiten-/Vergleichslink und vier gekennzeichnete Affiliate-Links.
- 16 Basismodelle in fünf Familien in die bestehende Datenbank aufgenommen, insgesamt 93 Kontomodelle bei sieben Anbietern. 8 belegte Angebotsmomentaufnahmen, 8 nicht verifizierte Preise (keine 0-$-Anzeige); KLING ohne eingerechneten Rabatt. Builder-150k-Limit widersprüchlich; kein unbelegter Cap. Evaluation und Sim-Funded Drawdown getrennt.
- Gezielter MFFU-Audit ergänzt, Veröffentlichung über bestehenden Wix-Codespaces-Weg; kein neuer Wix-Release nachgewiesen. Isolierte Blogentwürfe bleiben unverändert.

## 2026-12-18 – Konditionsabgleich NXT und FTMO; MyFundedFutures-Vorschau
- NextPropTrader: alle sechs regulären EUR-Preise und die Funded-/Payout-FAQ erneut abgeglichen; öffentliche und interne JSON-Dateien synchronisiert. Die 50-%-Aktion vom 16.12. ist abgelaufen, der Partnercode TGF10 bleibt als gemeldeter, nicht checkout-verifizierter Code erhalten. 95 € je 30 Tage manuell für bis zu fünf aktive Funded-Konten; Auszahlungsarten/-gebühren und Bearbeitung präzisiert.
- FTMO: 15 CFD-Modelle und öffentlich angezeigte 100k-Aktionspreise geprüft; Swing-Sonderfall ab 17.12. in Daten und Vergleich dokumentiert. Das separate offizielle Futures-Angebot (Growth/Pro, 6 Modelle, USD-Monatsabo, 90 % Payout Ratio) in Profil und Vergleich ergänzt; Monatsgebühr als solche gekennzeichnet, keine Annahme zum Futures-Partnertracking. Offizielle Preis-/Regelquellen verlinkt; kein Kauf/Checkout bestätigt.
- MyFundedFutures: isolierter, noindex-HTML-Entwurf unter `content/provider-drafts/myfundedfutures.html`, fünf Modellfamilien, aktuelle Quellen, Affiliate-Link ref=15601, Code KLING ohne unbelegten Rabatt. Für MFFU keine Sitemap-, Navigation- oder Vergleichsintegration vor Freigabe.
- Lokale HTML-/JS-Syntax- und JSON-Konsistenzprüfung; keine Wix-Live-Veröffentlichung.

## 2026-12-17 – Futures-Prop-Firm-Entwurf für priorisierte Veröffentlichung redaktionell aufgewertet
- Den bereits fertigen, isolierten Artikel `content/blog-drafts/futures-prop-firm.html` als nächstes geplantes SEO-Thema vor Instant Funding priorisiert und für die später freizugebende Veröffentlichung zwischen 23. und 30.12.2026 nachbearbeitet.
- Natürliche Ich-/Du-Ansprache, detaillierter, quellenbasierter Praxisvergleich **NextPropTrader Equity-/Intraday-Trailing und Funded-Consistency 30/20 %** vs. **4PropTrader EOD-Trailing und Performance-Consistency 40 % mit mindestens vier profitablen Tagen** samt direkter interner Verlinkung zu den bestehenden Anbieteranalysen.
- Quellen zu Futures-Kontraktgrößen und Anbieterbedingungen erneut gegen CME und offizielle FAQs geprüft, Quellenverzeichnis erweitert; zwei originale responsive SVG-Grafiken, SEO-Metadaten und Article-Schema bewahrt; Navigation und Footer zum neuen Menüpunkt „Über mich“ angeglichen.
- Strengere Veröffentlichungssicherung in `scripts/audit-editorial.mjs`: zwei SVGs, genau eine H1, gültige Quellen/Links und **weiterhin noindex/isolation von Build, Sitemap und Blog**. **Astro-/TypeScript-/Build-/Editorial-Audit erfolgreich** ([Actions #50057189160](https://github.com/martkling6/kling-trading-website/actions/runs/50057189160)).
- Veröffentlichung unverändert **nicht erfolgt**, ebenso bleibt Instant Funding im Entwurfsordner. Zeitplan und Detailprotokoll in `docs/BLOG_SERIE_FUNDED_2026-12-16.md` und Issue #4.

## 2026-12-17 – Bestehende Wissensseiten als sinnvolle Einstiege zu NPT und 4PropTrader vernetzt
- Drei konkrete, redaktionell eingebettete Kontextlinks/Regelbeispiele in vorhandenen Seiten ergänzt: Drawdown-Arten → NextPropTrader-Seriositätsabschnitt mit offizieller FAQ (Echtzeit-Equity-Trailing), Konsistenzrechner → NPT-/4PropTrader-Profile (30-%-/20-%- vs. 40-%-Regel), Wissen & Tools → beide Anbieter als Beispiele unterschiedlicher Handelsbedingungen. Bereits existierendes 4P-EOD-Beispiel beibehalten, keine zweite Vergleichsfunktion und keine neue Landingpage.
- Alle Fakten in offiziellen Anbieterquellen erneut abgeglichen; keine neuen Anbieterpreise, SEO-Titel, Beschreibungen, Canonicals oder Affiliate-URLs geändert. **Astro/TypeScript und vollständiger Build-Audit erfolgreich** ([Actions #50047198993](https://github.com/martkling6/kling-trading-website/actions/runs/50047198993)). Inhalt und geplante gestaffelte Artikelpublikation in Issue #6 dokumentiert.
- **Nur GitHub-Code geändert, nicht live**. Beide vorbereiteten Artikel bleiben unabhängig und unveröffentlicht; für Artikel 2 besteht weiterhin die gesonderte Freigabepflicht. 15.12. wird nicht zur Traffic-Analyse gezählt.

## 2026-12-17 – Traffic-Ausreißer aus der SEO-Erfolgsmessung ausgeschlossen
- Nutzer hat erklärt, dass die intensive Website-Arbeit und viele eigene Seitenaufrufe den Ausschlag vom **15.12.2026** verursachten. Deshalb ist dieser Tag für Analysen von realem Interesse, organischem Wachstum und Conversion **vollständig auszuschließen**.
- Im 28-Tage-API-Rohwert 156 Sitzungen, davon 131 am 15.12.; rechnerisch verbleiben **25 Sitzungen an 27 Tagen**, in denen weiterhin Eigenaufrufe enthalten sein können. Keine Aussage über 25 echte externe Besucher; die Gesamtzahl eindeutiger Besucher lässt sich nicht zuverlässig durch tagesweise Subtraktion bereinigen.
- Quellenkorrektur im Live-/Klickbasisbericht und Issue #2 dokumentiert. Keine Live-Webseitenänderung und kein zusätzliches Tracking.

## 2026-12-17 – 4PropTrader-Liveprüfung und Wix-Analytics-Messbasis erhoben
- Nach User-Release bestehende 4PropTrader-Seite und verknüpften Drawdown-Ratgeber auf echten Wix-Live-URLs **read-only geprüft**: HTTP 200, Index- und Open-Graph-Metadaten, Abschnitt „Erfahrungen und Regeln“, SVG/Mobilansicht, 40-%-Regel, bestehende Ratgeberlinks, Backlink sowie gekennzeichneter ursprünglicher Affiliate-Link bestätigt. [Actions #50040726323](https://github.com/martkling6/kling-trading-website/actions/runs/50040726323).
- Offizielle Wix Analytics Data API für 19.11.–16.12.2026 abgefragt: 156 Sitzungen / 151 ausgewiesene eindeutige Besucher. Davon am 15.12. 131 Sitzungen; nur 25 Sitzungen an allen übrigen 27 Tagen. Peak ohne Ursachenklärung **nicht als echten oder kaufbereiten Organic-Traffic ausgeben**.
- API unterstützt nur Gesamt-Analytics-Messarten (Sessions, Unique Visitors, Kontaktklicks, Sales/Orders/Forms), **keine outbound Affiliate-Klicks**. Wix Analytics „Button-Klicks“ ist seit 16.12. aktiviert; reale Linkzeilen im Wix-Verhaltensbericht und Consent weiter offen. Keine zusätzlichen Tracker, keine JavaScript-Änderung, kein erneuter Wix-Release.
- Bericht: `docs/LIVE_4PROPTRADER_WIX_KLICKBASIS_2026-12-17.md`; Issues #2 und #5 aktualisiert. 4PropTrader-Affiliate-Reaktivierung weiterhin **nicht nachgewiesen**.

## 2026-12-17 – NextPropTrader live bestätigt und 4PropTrader auf qualifizierte SEO-Klicks optimiert
- Nach User-Release Read-only-Verifikation der veröffentlichten NextPropTrader-Seite und des Kontextlinks aus dem Funded-Account-Ratgeber: HTTP 200 und alle gewünschten Inhalte/Grafiken/Links einschließlich Affiliate-Attributen und 95-€-Angabe bestätigt. [GitHub Actions #50035496364](https://github.com/martkling6/kling-trading-website/actions/runs/50035496364).
- Bestehendes 4PropTrader-Anbieterprofil um übersichtlichen, differenzierten Abschnitt zu „Erfahrungen und Regeln“ ergänzt: klare Trennung von belegbaren offiziellen Regeln und nicht behaupteten persönlichen Payout-Erlebnissen, Risiken, 40-%-Konsistenzbeispiel, mobile eigene SVG-Infografik zur Evaluation/Performance/Payout und drei zusätzliche FAQ-Fragen.
- EOD-Drawdown-Ratgeber verlinkt auf die vertiefte Anbieteranalyse; 4PropTrader-Seite verlinkt jetzt Auszahlungsratgeber, Drawdown-Modelle und Konsistenzrechner. Älteres ungültiges Payout-Tabellen-Markup korrigiert.
- **Keine erneute SEO-Snippet-Änderung**, keine neue Landingpage und **kein zusätzlicher Affiliate-Link**, solange Reaktivierung/Attribution für das 4P-Konto unbestätigt ist. Alte gekennzeichnete Links bleiben vorhanden.
- Neue CI-Regressionstests; **Astro/TS und Build-Audit erfolgreich** ([Actions #50035961380](https://github.com/martkling6/kling-trading-website/actions/runs/50035961380)). Details: `docs/SEO_4PROPTRADER_CONTENT_2026-12-17.md`, Issue #5. **4P-Neuerung nur im GitHub-Code**, manueller Wix-Release noch ausstehend; beide isolierten Blogartikel unverändert unveröffentlicht.

## 2026-12-17 – NextPropTrader-Seriositätsanalyse redaktionell und visuell vertieft
- Bestehendes Profil (keine neue SEO-konkurrenzierende URL) um fundierte „Ist NextPropTrader seriös?“-Einordnung aus offiziellen Quellen, bisheriger persönlicher Supporterfahrung und vorsichtig bewerteten externen Rezensionen ergänzt. Präzise Hinweise zu Hedging, Tradingzeiten, Equity-Trailing, Funded-Phase und Payout-Kriterien.
- Zwei originale, zur Website passende SVG-Infografiken samt Mobil-Alternativen und barrierearmen Bildbeschreibungen: Quellenmatrix statt pauschaler Anbieterbenotung und 30-%-/20-%-Consistency-Beispiel bei 10.000 $ Gesamtgewinn.
- Fehlerhafte 95-$-Funded-Gebühr im Alttext nach offiziellem Abgleich korrigiert auf **95 € für 30 Tage, manuell zu zahlen**, für maximal fünf aktive Funded-Konten zusammen; keine automatische Abonnementabbuchung. H1/Fazit/FAQ/Quellenstand entsprechend aktualisiert. Alte Evaluation-Preise nicht ohne neue Verifikation umdatiert.
- Bestehende Payout- und Konsistenz-Ratgeber sowie Drawdown-Erklärungen intern verlinkt, zusätzlich sachlicher Kontextlink aus dem Funded-Account-Ratgeber zum neuen Abschnitt. Alle bisherigen Affiliate-URLs erhalten; ein neuer, transparenter Partner-CTA nach der ausgewogenen Einordnung.
- Die seit 16.12. veröffentlichten SEO-Title-, Meta-Description- und OG-Felder absichtlich unverändert gelassen. Zielgerichtete CI-Prüfungen auf Links, Quellen, 2 Grafiken, 2 Mobilversionen und Affiliate-Disclosure erweitert. **Astro/TS und Build erfolgreich** ([Actions #50027778967](https://github.com/martkling6/kling-trading-website/actions/runs/50027778967)). Dokumentation: `docs/SEO_NEXTPROPTRADER_SERIOSITAET_2026-12-17.md`, Issue #5.
- **Nur GitHub-Code aktualisiert, keine Wix-Live-Veröffentlichung.** Zwei gestaffelte Blogentwürfe weiterhin isoliert und unveröffentlicht.

## 2026-12-17 – NextPropTrader/4PropTrader als SEO- und Affiliate-Schwerpunkte untersucht
- Verbundene Google Search Console, 14.09.–14.12.2026 (final): NextPropTrader 44 Klicks / 1.315 Impressionen / 3,35 % CTR; 4PropTrader 6 / 2.467 / 0,24 % CTR. Zusätzliche 28-Tage- und Keyword-Analysen, insbesondere „nextproptrader seriös“ (22 Klicks / 89 Impressionen in 28 Tagen) und „4proptrader“ (0 / 226 in 28 Tagen), durchgeführt.
- Google SERPs, offizielle Affiliateregeln und reputationsrelevante unabhängige Bewertungen betrachtet; Verifizierungslücken gekennzeichnet. Echte Nutzerprovisionen als Monetarisierungsnachweis, **nicht** aus GSC-Klicks extrapoliert.
- 4PropTrader-Reaktivierungsanfrage vom 15.12.2026 im verbundenen Postfach verifiziert; keine Aktivierungsbestätigung gefunden. Quelle der ursprünglichen E-Mail war service@, der offizielle Support ist support@; kein erneuter Versand ausgelöst.
- Priorisierung und Recherche unter `docs/SEO_POTENZIAL_NEXTPROPTRADER_4PROPTRADER_2026-12-17.md` dokumentiert und Issue #5 aktualisiert. **Keine Webseitenänderung oder Wix-Veröffentlichung**, vor allem keine vorzeitigen Snippet-Änderungen.

## 2026-12-17 – Wettbewerber derproptrader.de mit SEO-/Inhalts-Fokus analysiert
- Öffentliche Domainseiten zu Positionierung, Betreiber/Trust, Trading-Journal, Kontenvergleich, Anbieterprofilen, News, Experteninhalten und Affiliate-Transparenz untersucht; belegbare Stärken von nicht verifizierten Schlussfolgerungen getrennt.
- OpenSEO/DataForSEO fand **125 erfasste organische Keyword-Rankings** für die Domain im deutschen Markt; Beispiel „apex trader funding“: Position 9 im Datenstand 20.11.2026. **Keine verifizierten Besucher-, Umsatz- oder Backlinkzahlen** und keine direkte Gleichsetzung mit eigener GSC-Performance.
- Differenzierungsfelder für Kling Trading: öffentlich nachvollziehbare **Bewertungsmethodik**, datierte Quellen-/Regelverifikation je Modell, gezielter Longtail-SEO-Content und eigenständige zitierfähige Daten statt persönlicher Trading-Story-Kopie.
- Vollständige Analyse: `docs/KONKURRENZANALYSE_DERPROPTRADER_2026-12-17.md`. **Recherchedokument auf GitHub, keine Änderungen an Live-Webseite, Preisen, Modellfilter oder Veröffentlichungszeitplan.**

## 2026-12-17 – Freigegebene persönliche Über-mich-Seite im GitHub-Code umgesetzt
- Vom Nutzer abgenommene Vorschau als eigenständige responsive HTML-Seite `src/legacy/ueber-mich.html` und `public/about.css` umgesetzt: natürliche Betreiber-Vorstellung, redaktionelle Grundsätze, Affiliate-Transparenz, CTA zum bestehenden Anbietervergleich, grafisches MK-Motiv statt eines nicht vorhandenen Porträtfotos.
- Eindeutige SEO-Metadaten/Canonical und AboutPage-/Person-JSON-LD angelegt. In Sitemap aufgenommen (28 URLs). Navigation und Footer aller bekannten veröffentlichten Seiten (einschließlich der kanonischen 0DTE-Variante) um „Über mich“ ergänzt; responsive Standardnavigation bis Tabletbreite verbessert.
- Versehentlich in `public/style.css` stehenden Nicht-CSS-Text entfernt; keine Anbieterpreise, Affiliate-Ziele oder SEO-Snippets verändert. Beide zurückgehaltenen Artikel bleiben unveröffentlicht.
- `scripts/audit-site.mjs` prüft neue Seite, strukturierte Daten und About-Verlinkung auf Sitemap-Seiten. **GitHub Actions Astro/TS, Build und Audits erfolgreich** ([Run #50014208272](https://github.com/martkling6/kling-trading-website/actions/runs/50014208272)). Nachweis in Issue #7.
- **Nur GitHub-Code, kein Wix-Live-Release.** Veröffentlichung nach dem bewährten Nutzer-Codespaces-Befehl, anschließend Live-Prüfung.

## 2026-12-16 – Erste externe Redaktion für freiwillige Erwähnung kontaktiert
- Für Trading-Treff exklusiven, nicht öffentlichen Fachbeitragsentwurf zu tatsächlichem Futures-Drawdown-Spielraum und CME-ES/MES/NQ/MNQ-Kontraktwerten erstellt (`docs/outreach/trading-treff-gastbeitrag-drawdown-entwurf-2026-12-16.md`); Beispiele hypothetisch, Quellen genannt, KI-Unterstützung und erforderliche menschliche Endprüfung gekennzeichnet.
- Redaktionsempfänger über offizielle Kontaktseite verifiziert. iCloud-E-Mail mit sachlicher Themenanfrage an `info@trading-treff.de` **gesendet**; Betreff „Fachbeitragsvorschlag: 50K-Futures-Challenge – Drawdown und tatsächliches Risiko“, Status `submitted`, Gesendet-Kopie bestätigt.
- Kein Artikel an Dritte übertragen, keine Zusage, kein bezahlter/verabredeter Backlink. Rückmeldung offen. Dokumentiert in Issue #6. Keine Wix-Live-Änderung.

## 2026-12-16 – Interne SEO-Kontextlinks verbessert und Backlink-Chancen geprüft
- 7 neue, redaktionell eingebettete interne Kontextlinks über 5 existierende Seiten: Prop-Trading-Grundlagen, Trailing-Drawdown-Ratgeber, TopstepX-Ratgeber, NextPropTrader und 4PropTrader. Ziele: neuer Funded-Account-Ratgeber, aktueller Drawdown-Erklärartikel und bestehender Anbietervergleich.
- Früheren TopstepX-Hinweis auf inzwischen historische Plattform-/Rabattangaben präzisiert. Keine Änderung von SEO-Titel, Meta-Beschreibung, URL/Canonical, Anbieterpreisen, Affiliate-Links oder der zwei unveröffentlichten Artikel.
- `scripts/audit-site.mjs` prüft die sieben neuen Linkpfade auf Vorhandensein im gebauten HTML und jeweils existierendes Ziel. GitHub CI einschließlich Astro-Check und Build **erfolgreich** ([Run #49921668856](https://github.com/martkling6/kling-trading-website/actions/runs/49921668856)).
- OpenSEO-Backlink-Stichprobe für eigene Domain ohne erfasste Links/Referrer; Summary teils ohne Zahlen. Drei sachlich passende redaktionelle/Community-Kontaktpunkte recherchiert, keine Kontaktaufnahme oder gekauften Links; Details: `docs/SEO_INTERNE_LINKS_BACKLINKS_2026-12-16.md` und Issue #6.
- **Nur GitHub-Code aktualisiert, keine neue Wix-Live-Veröffentlichung.**

## 2026-12-16 – Neue Google-Crawl-Information zum Blogartikel
- Google Search Console hat den frisch veröffentlichten Funded-Account-Artikel auf Mobilgerät erfolgreich abgerufen (16.12.2026, 22:20:27 UTC). Befund: „Gecrawlt – zurzeit nicht indexiert“; Crawling und Indexierung erlaubt, Google-Canonical identisch mit deklariertem Canonical. Kurz nach Veröffentlichung kein belastbarer Anlass für erneute technische SEO-Änderungen.
- GitHub Issue #4 und PROJECT_STATUS.md auf aktuellen GSC-Befund aktualisiert. Der nächste Schritt ist die Indexierungsbeobachtung und planmäßige Veröffentlichung der beiden zurückgehaltenen Artikel; **keine Live-Änderung**.

## 2026-12-16 – Funded-Account-Artikel live verifiziert
- Nach vom Nutzer bestätigtem Codespaces-Release neuen Beitrag `https://www.kling-trading.de/funded-account.html` **extern über GitHub Actions** geprüft: HTTP 200, Title/Robots/Canonical, eine H1, zwei SVG-Diagramme, Article-JSON-LD, Kontextlinks, CSS, Blog-/Wissen-/Anbietervergleich-Verlinkungen, Wix-Sitemap und Nichtveröffentlichung der beiden Entwürfe. **18/18 Prüfungen bestanden** ([Actions #49917706535](https://github.com/martkling6/kling-trading-website/actions/runs/49917706535)).
- Die öffentliche `/sitemap.xml` ist ein Wix-Sitemap-Index; `/pages-sitemap.xml` listet den neuen Artikel korrekt. Erste Prüfung erforderte die Auflösung des Sitemap-Index, keine Website-Änderung nötig.
- Google Search Console meldet zur URL noch „URL ist Google nicht bekannt“ – Veröffentlichung bedeutet nicht automatische Google-Indexierung. Indexierung über GSC separat anfordern, dann verfolgen.
- Die übrigen Entwürfe zu Instant Funding und Futures Prop Firms liefern erwartungsgemäß 404 und bleiben unveröffentlicht. Keine erneute Wix-Veröffentlichung ausgelöst.

## 2026-12-16 – Drei Blogartikel fertig, erster technisch veröffentlichungsbereit
- Vollständige Ratgeber zu **Funded Account**, **Prop Trading ohne Challenge / Instant Funding** und **Futures Prop Firm** mit jeweils zwei originalen inline-SVG-Diagrammen, mobilem dunklem Kling-Trading-Design, erklärenden Beispielen, Quellen, FAQ und internen Verlinkungen erstellt.
- **Nur** `src/legacy/funded-account.html` als neue route-fähige Quelle auf `main`; Blog, Wissen, Vergleich und XML-Sitemap verlinken ausschließlich diesen Artikel. Neues CSS `public/blog-features.css`.
- Zwei weitere vollständige Artikel ausschließlich unter `content/blog-drafts/`, von Astro-Build und Sitemap ausgeschlossen. Veröffentlichung nur später nach eigener Freigabe und Quellenaktualisierung.
- Bestehenden Build um Editorial-Check erweitert: strukturierte Daten, SEO und Grafiken des ersten Artikels sowie Separation der Entwürfe. CI `npm run check` und `npm run build` **erfolgreich** ([Actions #49914488089](https://github.com/martkling6/kling-trading-website/actions/runs/49914488089)). Lokale Chromium-Previews bei 1440/390 px: keine JS-Fehler und kein horizontales Seiten-Overflow.
- Gestaffelter Rollout samt Freigabecheckliste in `docs/BLOG_SERIE_FUNDED_2026-12-16.md`, GitHub Issue #4. **Noch kein Wix-Live-Release**; bereits autorisierter erster Artikel muss über den funktionierenden Codespaces-Weg veröffentlicht werden.

## 2026-12-16 – Drei datengestützte Blog-Keyword-Chancen recherchiert
- OpenSEO/DataForSEO-Kennzahlen für Deutschland und aktuelle Google-Top-10-Suchergebnisse gegen die bestehenden 27 Sitemap-Seiten und Ratgeber geprüft.
- Drei thematisch abgegrenzte Keyword-Cluster priorisiert: Funded Account (1.300/Monat, KD 11), Prop Trading ohne Challenge (50/Monat, KD 0; Instant-Funding-Cluster), Futures Prop Firm (320/Monat, KD 10).
- Empfehlung: zuerst einen eigenständigen fundierten Funded-Account-Ratgeber schreiben. Details: `docs/SEO_KEYWORDS_BLOG_2026-12-16.md`, Issue #4. Keine Live-Seitenänderung.

## 2026-12-16 – Microsoft Clarity auf Wix-Headless-Webseite live bestätigt
- Nutzer hat Microsoft Clarity als Wix-Integration eingerichtet. Live-Diagnose per echtem Chrome auf Startseite, Anbietervergleich und 4PropTrader: Clarity-Skript wird über Wix dynamisch nachgeladen; Netzwerkrequests zu Microsoft-Clarity-Endpunkten beobachtet ([Actions #49886279970](https://github.com/martkling6/kling-trading-website/actions/runs/49886279970)).
- Clarity erscheint nicht im Server-HTML; **keinen zusätzlichen Clarity-Code in GitHub einbauen**. Nur lesende Diagnose-Workflow-Datei in GitHub ergänzt; Live-Seite nicht verändert.
- Prüfung offen: Clarity-Dashboard zeigt Sessions, Wix Button-Klick-Bericht zeigt Affiliate-Klicks nach Anbieter, Datenschutz/Clarity-Consent-Signal ist korrekt konfiguriert. Netzwerkrequest allein belegt weder Speicherung noch rechtskonforme Einwilligung.

## 2026-12-16 – Wix-Klicktracking aktiviert; Analysemöglichkeiten geprüft
- Nutzer hat Wix Analytics Button-Klick-Tracking aktiviert; Datenwirksamkeit speziell für dynamisch erzeugte Affiliate-Links noch nicht verifiziert.
- Geeignete Ergänzungsmöglichkeiten: PostHog Cloud EU für benannte Affiliate-Klick-Events und Besucherpfade mit Heatmaps/Session Replay; Microsoft Clarity für ergänzende visuelle Verhaltensanalysen.
- Kein externes Tracking-Skript eingebaut. Einwilligungsabhängiges Laden und Datenschutz-Prüfung vor Implementierung vorgesehen.

## 2026-12-16 – Issue #2 Affiliate-Klickmessung gezielt begonnen
- Im Code des bestehenden Anbietervergleichs sechs Anbieter und dynamische Affiliate-Links überprüft; kein eigener Klick-Event-Tracker erkennbar.
- OpenSEO Google Analytics ist nicht verbunden. Als mögliche vorhandene Quelle Wix Analytics „Button-Klicks“ identifiziert; Funktion für die konkrete Headless-Seite noch nicht bestätigt.
- GitHub Issue #2 mit Ergebnis und Datenschutz-/Dublettenprüfung aktualisiert; keine Website- oder Trackingänderungen durchgeführt.

## 2026-12-16 – Wix-Live-SEO erfolgreich verifiziert
- Nach vom Nutzer bestätigtem Codespaces-Release die drei Seiten `/4proptrader.html`, `/nextproptrader.html` und `/post/der-trailing-drawdown.html` direkt über GitHub Actions abgerufen.
- Alle drei Seiten antworten mit HTTP 200; SEO-Titel, Meta-Beschreibung, Open-Graph-Titel und -Beschreibung stimmen mit dem freigegebenen Code überein ([Live-Prüfung #49881407486](https://github.com/martkling6/kling-trading-website/actions/runs/49881407486)).
- Lese-only-SEO-Prüfskript `scripts/verify-live-seo.mjs` und separate Workflowdatei angelegt; im etablierten CI-Build zusätzlich explizit per Commit-Kennzeichen `[verify-live]` ausführbar.
- Search Console muss die Änderungen erst neu crawlen; Wirksamkeitsmessung nach vollständigem 28-Tage-Zeitraum um den 19.01.2027 in Issue #5 vorgemerkt. Neue ChatGPT-Automation wegen Limits (fünf aktive Aufgaben) nicht möglich.

## 2026-12-16 – Zielgerichtete CTR-Snippet-Optimierung vorbereitet
- Nur SEO-Titel, Meta-Beschreibung und OG-Titel/-Beschreibung auf den bestehenden 4PropTrader-, NextPropTrader- und Trailing-Drawdown-Seiten angepasst. Keine Änderungen an H1, Fließtext, Preisen, Affiliate-Links oder Wix-Konfiguration.
- Bewusst keine ungeprüfte Jahresangabe 2027 in SEO-Titeln.
- Den vorhandenen Build-Audit um gezielte Meta-/Robots-Regressionstests für die drei gerenderten Seiten erweitert.
- GSC-Baseline, genaue Titel und Folgeprüfung unter `docs/SEO_SNIPPETS_2026-12-16.md`; GitHub Issue #5 dokumentiert Veröffentlichung und Nachmessung.
- GitHub Actions `npm run check` und `npm run build` inkl. neuer Snippet-Regressionstests erfolgreich ([Lauf #49876346330](https://github.com/martkling6/kling-trading-website/actions/runs/49876346330)); zur manuellen Wix-Veröffentlichung bereit.
- **Nur GitHub-Code geändert; Wix-Live-Veröffentlichung nicht ausgelöst.**

## 2026-12-16 – Search-Console-Analyse bereinigt
- Auf Nutzerwunsch 11.–13.12.2026 aus dem zuvor ausgewerteten Zeitraum entfernt, Daten direkt aus der verbundenen Search Console neu abgefragt.
- Bericht `docs/SEO_GSC_2026-12-16.md` mit neuen Klicks, Impressionen, CTR und Positionen aktualisiert; Priorisierung weiterhin 4Proptrader, NextPropTrader und Trailing Drawdown.
- Hinweis: Eigene Klicks aus früheren Tagen sind dadurch nicht nachweislich eliminiert; keine Live-Webseite geändert.

## 2026-12-16 – Issue #1 abgeschlossen (GSC-Leistungsanalyse)
- Google Search Console über OpenSEO erfolgreich verbunden und echte Suchdaten für 2026-09-13 bis 2026-12-13 sowie die letzten 28 Tage ausgelesen.
- Datenbasierte SEO-Priorisierung unter `docs/SEO_GSC_2026-12-16.md` abgelegt; keine Live-Seiten geändert.
- Issue #1 als abgeschlossen dokumentiert; nächster Arbeitsschritt ist gezielte 4Proptrader-Snippet-Optimierung.

## 2026-12-16 – Issue #1 gestartet (Google Search Console)
- Projektstatus und Arbeitsanweisungen gelesen; keine erneute allgemeine SEO-Prüfung gestartet.
- Im Repository liegen bislang keine Search-Console-Leistungsdaten für Klicks, Impressionen, CTR und Suchpositionen vor.
- Direkte Search-Console-Anbindung über OpenSEO zur Verbindung vorgeschlagen; noch nicht verbunden, daher keine Ranking-Auswertung behauptet.
- Issue #1 bleibt offen, bis Datenzugriff und datengestützte Priorisierung möglich sind.

## 2026-12-16 – Projektverwaltung eingeführt
- Verbindlichen Projektstatus, Arbeitsanweisungen und Changelog im Repository eingerichtet.
- Bestehende Funktionalität und offene Arbeiten konsolidiert, ohne Website-Quellcode oder Live-Seite zu verändern.
- GitHub-Issue-Backlog für nachweisbare nächste Schritte eingerichtet.
- Wix-Release-Problem als blockiert dokumentiert; kein Release ausgelöst.

## Bestehender Stand vor Einführung
- Anbieter-/Kontomodellvergleich, SEO-Seiten, Anbieterprofile, Sitemap und Audits bereits entwickelt.
- GitHub Actions: Build-Workflow vorhanden; manueller Wix-Release wegen Site-ID-404 pausiert; Diagnoselauf erfolgreich (nur Login).
- Details und Einschränkungen siehe `PROJECT_STATUS.md`.
