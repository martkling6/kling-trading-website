# 4PropTrader: SEO-/CTR- und Affiliate-Conversion-Vorbereitung
**17.12.2026 · GitHub main fertig, noch nicht live per Wix-Release.** Enthält keine Änderung der bisherigen Meta-Snippets und **keine Änderung der Affiliate-URL**; Partnerkonto-Reaktivierung steht aus.

## Anlass und Datenbasis
- Verbundene Google Search Console, 14.09.–14.12.2026 (final): `/4proptrader` **6 Klicks / 2.467 Impressionen / 0,24 % CTR / Ø Position 6,8**.
- `4proptrader` als einzelne Suchanfrage 1 Klick / 1.565 Impressionen / Ø Position 6,4 – stark navigationsorientiert, Homepage des Anbieters dominiert; deshalb nicht alle Impressionen als für Affiliate verwertbar behandeln.
- Relevante Nebenintentionen: `4proptrader erfahrung(en)`, `4proptrader regeln`, EOD-Trailing, Daily Loss Limit, Payout-Caps, 40-%-Konsistenzregel.
- SEO-Titel, Meta-Description und beide OG-Felder wurden **bereits 16.12.2026 geändert und veröffentlicht**. Seitdem noch keine aussagekräftigen 28 Tage finalisierter Daten; **deshalb bewusst unverändert gelassen**.

## Änderungen
1. Bestehende `src/legacy/4proptrader.html` erweitert statt neuer Landingpage: nach Überblick neuer Fokusabschnitt `#erfahrungen-und-regeln` mit menschlichem Du-/Ich-Stil und transparenter Trennung von offiziell dokumentierten Regeln und persönlichen Einschätzungen. Keine erfundenen Payout-Erfahrungen oder Seriositätsgarantien.
2. **Eigene eingebettete SVG-Infografik** für das beispielhafte 50K-Futures-Konto: Evaluation mit EOD-Drawdown 2.500 $ / mindestens fünf Handelstage; Performance-Konto mit separatem Daily Loss Limit 1.250 $; 40-%-Gewinntag-Regel und mindestens vier profitablen Tagen; erste Auszahlung maximal 2.000 $ plus zusätzliche Bedingungen. Titel und Beschreibung in SVG, Bildunterschrift mit offiziellen Regelquellen, **eigene mobile HTML-Kartenansicht**.
3. Verständliche Vor-/Nachteils-Abwägung und ein 40-%-Rechenbeispiel (bester Handelstag 1.500 $ → mindestens 3.750 $ maßgeblicher Zyklus-Gesamtgewinn, wenn der beste Tag gleichbleibt). Mathematische Veranschaulichung, keine Aufforderung zu höheren Risiken.
4. Links zu **vorhandenen** `/prop-trading-konsistenzregel.html`, `/prop-trading-auszahlung.html` und `/prop-trading-drawdown-arten.html`; umgekehrt ein redaktioneller Kontextlink vom Drawdown-Ratgeber zum 4PropTrader-Regelabschnitt. Keine duplizierten eigenständigen Ratgeber.
5. Weitere aussagekräftige FAQ-Fragen zu Seriosität (ohne Auszahlungsversprechen), Daily Loss Limit und Consistency; offizielle Futures-Performance-Regeln in Quellenliste. Hero-Sprache „Wir erklären“ → persönliches „Ich zeige dir“ an den übrigen Content angepasst.
6. Vorhandenes, nicht korrekt verschachteltes Payout-HTML `<p><div...` syntaktisch korrigiert (semantisch valider Tabelle-plus-Absatz-Aufbau).
7. **Aktuelle Affiliate-Lage:** Bisheriger Link `https://4proptrader.com/?referrer=martin-6394` blieb unverändert und ist auf Seite bereits mehrfach als Werbung markiert. Weil die Reaktivierung des 4PropTrader-Partnerkontos noch nicht bestätigt ist, wurde **kein zusätzlicher Partner-Link eingefügt und kein funktionierendes Referral-Tracking behauptet**. Reminder an `support@4proptrader.com` vom 17.12.2026 bereits versandt. Die neue interne CTA führt daher neutral zu Kontomodellen innerhalb derselben Seite.
8. Spezifische Regressionstests in `scripts/audit-site.mjs`: Abschnitt, Grafiken/Mobilvariante, Quellen, drei Ratgeberlinks, Kontextlink, bestehende Partnerlinks inklusive `rel=sponsored nofollow`, nur eine H1 und valide Payout-Tabelle.
9. **Astro/TypeScript & Build + SEO-/Daten-/Editorial-Audit erfolgreich**: https://github.com/martkling6/kling-trading-website/actions/runs/50035961380.

## Verifizierte offizielle Primärquellen
- [4PropTrader Futures Evaluationsregeln und EOD-Pro-Drawdown](https://4proptrader.com/de/futures/evaluation-rules-parameters)
- [Futures-FAQ: 50 % Daily Loss Limit nur Performance, 4 Payout-Caps, Handelstage und Preise](https://4proptrader.com/en/faq/futures)
- [Futures-Performance-Regeln, 4 profitable Tage, 40 % Konsistenz](https://4proptrader.com/de/funded/funded-trader-rules-futures)
- [Terms (Konsistenz und Payout-Bedingungen)](https://4proptrader.com/en/terms)

## Grenzen / Erfolgsmessung
- Noch kein Wix-Live-Release dieser neuen Inhaltsfassung und **keine Bestätigung über 4PropTrader-Referral-Aktivierung**.
- Keine Garantie, dass Google Snippets übernimmt, mehr Klicks schickt oder Affiliate-Provisionen entstehen. Zum 19.01.2027 das bereits geplante finale 28-Tage-CTR- und Rankingfenster auswerten. Spezifische Änderungen an Marken-Title oder Description erst danach datenbasiert entscheiden.
- Vor der Live-Veröffentlichung: keine aktuellen Rabatt- oder Checkout-Aussagen aus einer alten Preistabelle hochstufen. Zwei vorbereitete anderen Blogartikel bleiben isoliert unveröffentlicht.
- Nutzer veröffentlichte zuvor die NextPropTrader-Optimierung am 17.12.; der **read-only GitHub Live-Check** hat danach **HTTP 200 und alle neuen Elemente** (Seriosität, Grafiken, 95 €, Links, Affiliate-Attribute) auf der echten Website bestätigt: https://github.com/martkling6/kling-trading-website/actions/runs/50035496364.
