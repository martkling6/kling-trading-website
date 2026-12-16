# Arbeitsanweisungen für KI-Agenten – Kling Trading

## Vor jedem Arbeitsauftrag
1. `PROJECT_STATUS.md`, `AGENTS.md`, relevante GitHub Issues und `CHANGELOG.md` lesen.
2. Für konkrete Änderungen betroffene Code-/Daten-Dateien prüfen; bestehende Funktionalität **nicht anhand von Erinnerung allein** annehmen oder verneinen.
3. Dublettencheck: bestehender Anbietervergleich, Filter, Anbieterprofile, SEO-Ratgeber, Sitemap und Audit sind bereits vorhanden.
4. Eine konkrete priorisierte Aufgabe mit Ziel, Änderung und überprüfbarem Abschluss bearbeiten. Keine allgemeinen Wiederholungsaudits ohne Anlass.

## Implementierung und Nachweis
- GitHub `main` ist Quellcode-Referenz, **nicht** automatisch Nachweis des Live-Zustands.
- Nur tatsächlich geprüfte Resultate als geprüft kennzeichnen. `npm run check` und `npm run build` nutzen, wo möglich.
- Bei Anbieterpreisen, Regeln, Rabatten und Payouts aktuelle **offizielle** Quellen verifizieren; Unbestätigtes kennzeichnen. Nicht raten.
- Bestehende Seiten und interne Links erhalten; Änderungen auf Duplicate Content, SEO und Affiliate-Transparenz prüfen.
- Änderungen an Deploy-Workflow, Domain, Site-ID, App-ID, Authentifizierung und Wix-Konfiguration sind risikoreich: **nicht ohne konkrete Ursache und Freigabe umstellen**.
- **Keine Wix-Live-Veröffentlichung**, sofern nicht explizit beauftragt. Der GitHub-Actions-Release ist wegen Wix-404 pausiert.
- Keine Zugangsdaten, API-Keys oder Tokens in Dateien, Issues oder Logs schreiben.

## Nach jedem Auftrag
- Issue aktualisieren oder schließen **nur bei nachgewiesenem Abschluss**.
- `CHANGELOG.md` um sachlichen Eintrag ergänzen; `PROJECT_STATUS.md` nur bei Statusänderung anpassen.
- Nutzer kurz informieren: Was wurde geändert, wo (Commit/Issue), was wurde geprüft, was bleibt offen, ob live veröffentlicht.
- Fehlende Informationen benennen statt eine vermeintlich neue Funktion zu erfinden.

## Priorität
Mehr qualifizierter SEO-Traffic und messbare Affiliate-Conversions; keine parallelen oder redundanten Tools ohne belegten Zusatznutzen.
