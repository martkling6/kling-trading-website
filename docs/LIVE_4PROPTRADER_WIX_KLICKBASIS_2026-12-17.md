# 4PropTrader-Liveprüfung und Wix-Klickmessung – 17.12.2026

**Zweck:** Nach dem vom Nutzer über Codespaces bestätigten Wix-Release die neue 4PropTrader-Version nachweisbar live prüfen und feststellen, ob wir für Affiliate-Conversion-Optimierung bereits belastbare Klickdaten haben. **Keine weitere Veröffentlichung, keine neuen Tracker, keine Nutzerereignisse künstlich erzeugt.**

## Technische Liveprüfung (erledigt)

- Read-only GitHub Actions: [#50040726323](https://github.com/martkling6/kling-trading-website/actions/runs/50040726323); separater read-only Lauf [#50040726237](https://github.com/martkling6/kling-trading-website/actions/runs/50040726237).
- [x] `https://www.kling-trading.de/4proptrader.html`: HTTP **200**; SEO-Titel, Description und OG-Angaben erwartungsgemäß; eigener Abschnitt `#erfahrungen-und-regeln`; Grafik `fourCheckTitle`, mobile `four-mobile`; 40-%-Regel; Quellen und Links zum Auszahlungsratgeber, Drawdown-Artikel und Konsistenzrechner.
- [x] Beworbener Link im öffentlich ausgelieferten HTML erhalten: `https://4proptrader.com/?referrer=martin-6394`, `rel="sponsored nofollow noopener noreferrer"`. **Das beweist weder korrekte Affiliate-Attribution noch die Reaktivierung des deaktivierten Kontos.**
- [x] `https://www.kling-trading.de/prop-trading-drawdown-arten.html`: HTTP **200**; Kontextlink zur 4PropTrader-Regelvertiefung live enthalten.
- [x] Kein Wix-Deployment aus diesen Prüfläufen; nur Github-Änderung an read-only `scripts/verify-live-seo.mjs`, ausgelöst mit `[verify-live]`. Skript prüft künftig auch das neue 4P-Modul.

## Was Wix Analytics aktuell tatsächlich berichtet

Per **offizieller Wix Analytics Data API** des bestehenden Wix-Site-Kontextes, 28 **abgeschlossene** Tage **19.11.2026 bis einschließlich 16.12.2026** (Ende des API-Datumsintervalls ist exklusive 17.12.2026) abgefragt:

- **156 Sitzungen** (`TOTAL_SESSIONS`).
- **151 von Wix ausgewiesene eindeutige Besucher** (`TOTAL_UNIQUE_VISITORS`).
- Am **15.12.2026: 131 Sitzungen und 129 eindeutige Besucher**; Anteil **84,0 %** der im Zeitraum ausgewiesenen Sitzungen.
- **Ohne den 15.12.: 25 Sitzungen** im verbleibenden 27-Tage-Intervall. Am **16.12.: 6 Sitzungen**.
- **Nutzerklärung am 17.12.2026:** Durch die intensive gemeinsame Webseitenbearbeitung und zahlreiche eigene Aufrufe ist der Peak am 15.12. für die Erfolgsauswertung **nicht repräsentativ**. **Verbindliche Bereinigungsregel: 15.12.2026 vollständig aus Traffic-Trend, Durchschnitt und Conversion-Bewertungen ausschließen.** Das rohe API-Ergebnis (131 Sitzungen) bleibt nur als erklärter Ausreißer dokumentiert. Die rechnerisch verbleibenden **25 Sitzungen an 27 Tagen** sind weiterhin *nicht* gleich 25 reale fremde Besucher: Eigene Aufrufe können auch an anderen Tagen enthalten sein, und die Wix-Daten sind nicht nach Herkunft bereinigt. Die 151 Unique Visitors der Rohsumme lassen sich nicht durch einfaches Subtrahieren tagesweiser Unique Visitors in einen verlässlichen bereinigten Unique-Wert umrechnen. Aus Sitzungen nicht auf Affiliate-Klicks oder Käufe schließen.

**API-Grenzen:** `GET https://www.wixapis.com/analytics-ng/v2/site-analytics/data` stellt nur die offiziellen Messarten `TOTAL_SESSIONS`, `TOTAL_UNIQUE_VISITORS`, `CLICKS_TO_CONTACT` (Kontakt via Mail/Telefon/WhatsApp), `TOTAL_FORMS_SUBMITTED`, `TOTAL_ORDERS`, `TOTAL_SALES` zur Verfügung. **Kein `affiliate_click` / kein Bericht über ausgehende Links in dieser API**, daher **keine behauptete Zahl tatsächlicher Affiliate-Weiterleitungen**.

**Vorhandenes Tracking:** Wix Analytics „Button-Klicks“ vom Nutzer am 16.12.2026 im Dashboard aktiviert, Microsoft Clarity von Wix eingebunden und im Live-Browser technisch bereits nachgewiesen (siehe Issue #2). Click-Tracking ist von Einwilligung abhängig und in einer Headless-Seite für dynamisch gerenderte Partnerlinks bislang nicht verifiziert. **Kein zusätzliches Skript installieren, solange wir keine Lücke nachgewiesen haben.**

## Nächster konkreter Schritt

Der Wix Analytics **Behavior / Button Clicks**-Report ist im Wix Dashboard erreichbar. Wix dokumentiert dort tatsächlich Klicks auf Buttons, Links und Bilder, mit Gesamtklicks, einzigartigen Klicks und CTR. Für unsere Headless-Affiliatelinks **muss die Erfassung erst durch echte Report-Zeilen belegt werden**. Aus offiziellen Quellen:

- [Wix-Analytics-Berichte öffnen](https://manage.wix.com/dashboard/fb83b976-ad18-46a9-b445-3dd9e9c68f38/analytics/reports)
- [Verhalten / Behavior](https://manage.wix.com/dashboard/fb83b976-ad18-46a9-b445-3dd9e9c68f38/analytics/overviews/behavior)
- [Wix-Hilfe zu Button-Klicks](https://support.wix.com/en/article/wix-analytics-about-your-behavior-reports)
- [Wix-Analytics-API-Dokumentation](https://dev.wix.com/docs/api-reference/business-management/analytics/data/get-analytics-data)

Im Report Zeitraum ab 16.12.2026 wählen und prüfen, ob diese beiden Live-Ziele **pro Anbieter beziehungsweise Button** als Klicks auftauchen:
- `https://nextproptrader.com/partner/kling`
- `https://4proptrader.com/?referrer=martin-6394`.

Wenn vorhanden: pro Anbieter `outbound_clicks` und echte Anbieter-Landingpage-Sitzungen getrennt dokumentieren (nicht von GSC-Klicks auf ein und dieselbe Person zurückrechnen). Wenn keine Daten vorhanden: zunächst prüfen, ob echte Einwilligung und reale Klicks im Zeitraum vorlagen, bevor zusätzliche datenschutzrechtlich sensible Eventinstrumentierung geplant wird.

**Wichtig:** Den Partnerkontostatus von 4PropTrader weiterhin separat beim offiziellen Support klären. Die bereits am 17.12. versandte freundliche Erinnerung erneut zu senden wäre verfrüht. SEO-Snippet-Wirkung anhand finalisierter GSC-Daten frühestens wie geplant im Januar beurteilen.

**Kein Wix-Release erforderlich für diesen Bericht**; nur GitHub-Dokumentation und read-only Prüfskript geändert. Beide isolierten Blog-Entwürfe bleiben unveröffentlicht.
