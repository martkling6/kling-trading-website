# Kling Trading – Redaktionelle Blogserie (3 Artikel)

**Erstellt:** 16.12.2026 · Keyword-Recherche: `docs/SEO_KEYWORDS_BLOG_2026-12-16.md` · Design: `public/blog-features.css`.
**Veröffentlichungsstrategie:** **nur Artikel 1** beim nächsten autorisierten Wix-Release veröffentlichen; Artikel 2 und 3 sind vollständige **unveröffentlichte HTML-Entwürfe** außerhalb des Astro-Routenverzeichnisses.

## Status und Zielseiten

| Reihenfolge | Status im Code | Thema | Ziel-URL nach Veröffentlichung | Quelldatei |
|---|---|---|---|---|
| 1 | **Live veröffentlicht und technisch verifiziert (16.12.2026)** | Funded Account erklärt – Kosten, Regeln & Weg zum Konto | `/funded-account.html` | `src/legacy/funded-account.html` |
| 2 | isolierter Entwurf, **nicht im Build** | Prop Trading ohne Challenge – Instant Funding | `/prop-trading-ohne-challenge.html` | `content/blog-drafts/prop-trading-ohne-challenge.html` |
| 3 | isolierter Entwurf, **nicht im Build** | Futures Prop Firms – Funding, Regeln und Kosten | `/futures-prop-firm.html` | `content/blog-drafts/futures-prop-firm.html` |

Alle Beiträge sind eigenständig verfasst, nicht aus anderen Webseiten übernommen. Inhalt: ungefähr 1.350–1.600 Wörter je Beitrag, zwei **eigene inline-SVG-Diagramme** pro Artikel (responsive und barrierearm mit `title`/`desc`), übersichtliche Kapitel, sinnvoll platzierte interne Links auf bestehende Ratgeber/Anbieterprofile, offizielle externe Quellen, FAQ und konkrete Risikohinweise. Keine erfundenen Preis-/Payout-Versprechen. Je Beitrag eigene Title- und Meta-Description-Strategie, kanonische URL und Article JSON-LD.

## Artikel 1 – live veröffentlicht und geprüft (16.12.2026)

- Nur `src/legacy/funded-account.html` erzeugt eine zusätzliche Astro-Route.
- `src/legacy/blog.html`, `src/legacy/wissen.html` und `src/legacy/anbietervergleich2027.html` verlinken den Artikel kontextbezogen.
- `public/sitemap.xml` enthält genau diese neue Artikel-URL, nicht die Entwürfe.
- `npm run check` und `npm run build` prüfen alle bestehenden Seiten, das neue HTML und die beiden isolierten Entwürfe.
- Veröffentlichungsbefehl in der **bereits authentifizierten Codespaces-Umgebung**: `git pull origin main && npm run build && npx wix release`. Der bestehende GitHub-Actions-Auto-Deploy bleibt pausiert; keine Wix-Site-ID, API-Key- oder Konfigurationseinstellungen geändert.
- **Erledigt 16.12.2026:** Nutzer hat interaktiven Codespaces-Wix-Release bestätigt. Live-Prüfung [Actions #49917706535](https://github.com/martkling6/kling-trading-website/actions/runs/49917706535) mit 18/18 erfolgreichen Checks: Artikel 200, Metadaten, strukturierte Daten, SVGs, CSS, interne Links, Wix `pages-sitemap.xml`, die zwei geplanten Artikel weiter 404. Google URL-Prüfung: „URL ist Google nicht bekannt“, gesonderte Indexierungsanforderung erforderlich.
- **Nur nach erfolgreich bestätigtem Release** die Live-URL `https://www.kling-trading.de/funded-account.html` (HTTP 200, Meta-Tags, lesbarer Artikel, SVGs) und die Blog-/Wissen-Verlinkungen im Browser prüfen. Danach ggf. Indexierung über Search Console beantragen. Nicht „live“ melden, wenn nur CI erfolgreich war.

## Priorisierung aktualisiert am 17.12.2026 – Futures zuerst

Nach Analyse der eigenen Google-Einstiegsseiten und erster Affiliate-Provisionen wurde mit dem Nutzer besprochen, **Futures Prop Firm vor Instant Funding** zu veröffentlichen. Das erste Ziel ist passgenauer Traffic zu den vorhandenen Futures-Anbieterprofilen NextPropTrader und 4PropTrader.

- [x] Futures-Entwurf `content/blog-drafts/futures-prop-firm.html` am **17.12.2026** redaktionell überarbeitet: natürlicher persönlicher Ich-/Du-Ton; neue, quellenbasierte Gegenüberstellung von **Equity-Intraday-Trailing (NextPropTrader)** und **EOD-Trailing (4PropTrader)** sowie der jeweiligen Funded-Konsistenzregeln. Relevante Kontextlinks führen zu den bestehenden Anbieterprofilen, nicht direkt auf unbestätigt aktive 4PropTrader-Affiliate-URLs.
- [x] CME-Kontraktwerte für ES/MES/NQ/MNQ und offizielle aktuelle Anbieterregelquellen überprüft, Quellenliste ergänzt; zwei bereits vorhandene eigene SVGs und responsive Gestaltung bewahrt.
- [x] Navigation und Footer zum inzwischen veröffentlichten Menüpunkt `Über mich` synchronisiert. SEO-Titel, Description, Canonical und Article-Schema noch nicht als veröffentlicht umdatiert.
- [x] Spezifische `audit-editorial.mjs`-Prüfung ergänzt: Originalquellen, genaue NPT-/4P-Profile, zwei Grafiken, eine H1 und **weiterhin strikt isoliert** von Sitemap, Blog, Wissen und gebauter Site.
- [ ] **Erst nach gesonderter Nutzerfreigabe im vorgesehenen Fenster 23.–30.12.2026** den Futures-Artikel als einzelnen öffentlichen Beitrag übernehmen, Veröffentlichungsdatum und Schema setzen, passenden Blog-/Wissen-/Vergleichslinks ergänzen, Build und Wix-Live-Release getrennt bestätigen.
- [ ] **Instant Funding bleibt als vollständiger isolierter Entwurf** bestehen, mit 7–14 Tagen Abstand nach Futures veröffentlichen, wenn gesondert freigegeben.
- [ ] Vor dem tatsächlichen Release veränderliche Anbieterregeln und Checkout erneut überprüfen.

Die nachfolgende Chronologie ist die **ursprüngliche** Planung vom 16.12.2026; die oben dokumentierte neue Reihenfolge hat Vorrang.

## Geplante Veröffentlichungsabstände (unverbindlicher Vorschlag)

- Artikel 1: sobald erster Release erfolgt.
- Artikel 2: ca. 7–14 Tage später.
- Artikel 3: weitere 7–14 Tage danach.

Die Datumsabstände sind **kein automatischer Zeitplan**; Entwürfe bleiben unveröffentlicht, bis der Nutzer die konkrete Freigabe erteilt.

### Promotion von Artikel 2 oder 3 (erst nach Freigabe)

1. Vor dem Verschieben offizielle Quellen, Produktnamen, Payout-Bedingungen und die inhaltliche Aktualität erneut kontrollieren; neue Programme können nach 16.12.2026 anders heißen.
2. Exakt **einen** Entwurf unter `src/legacy/<ziel-slug>.html` in den veröffentlichten Quellbestand übernehmen.
3. `<meta name="robots" content="noindex...">` zu `index,follow,max-image-preview:large` umstellen; das **tatsächliche Publikationsdatum** in Byline und `datePublished`/`dateModified` der Article-JSON-LD setzen; „Entwurf/Veröffentlichung folgt“ aus HTML entfernen.
4. Eine **einzige** neue Sitemap-URL und passende Blog-/Wissen-Links ergänzen. Bestehende Artikel gegenseitig nur dort verlinken, wo die Ziele wirklich live sind.
5. `scripts/audit-editorial.mjs` so erweitern, dass der neue Artikel als veröffentlicht gilt und der jeweilige Entwurf nicht mehr als unveröffentlicht geprüft wird. `npm run check` und `npm run build` inkl. Audits erfolgreich ausführen.
6. Erst nach Freigabe via Codespaces/Wix deployen; Live-URL, Metadaten, Grafiken, interne Links und ggf. Search-Console-Indexierung prüfen.

## SEO und Qualitätssicherung

- Keywords sind **SEO-Tool-Schätzungen**, keine garantierten Google-Klicks. Die 3 Cluster unterscheiden sich von bereits vorhandenen Inhalten zu Drawdown, Auszahlungen, Konsistenz und allgemeinem Prop-Trading.
- Artikel 1 als Hub zum Vergleich und zu Regelratgebern; Artikel 2 fokussiert Kaufentscheidung „ohne Evaluation“, Artikel 3 Futures-Kontrakttechnik und Prop-Firm-Regeln – **kein zweiter Finder/Anbietervergleich**.
- Die SVGs sind skalierbar und inline, keine fremden Logos/Screenshots, keine externen Bildserver, kein neues Analytics-Skript; Microsoft Clarity bleibt allein über Wix eingebunden.
- Google entscheidet selbst, welches Snippet tatsächlich in der Suche angezeigt wird. Wirkung erst nach Indexierung und hinreichend finalisierten GSC-Daten beurteilen.
- Keine automatische Wiederverwendung dieser Drafts als öffentlich erreichbare URLs. Dateipfade unter `content/blog-drafts/` sind bewusst außerhalb von `src/legacy/` und `public/` gewählt.
