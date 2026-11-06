# Fortschritt (Übergabe-Blöcke)

Neueste Einträge unten. Format: Skill uebergabe.

## Übergabe 2026-11-06 – Gerüst (Projekt-Chat „Polymarket")
- Erledigt: Repo-Gerüst angelegt: CLAUDE.md, .mcp.json (botxray), requirements.txt, pyproject.toml, .gitignore, 8 Agenten, 5 Skills, src/-Pakete, Rauchtest tests/test_struktur.py, docs/ (Video- und Werkzeug-Analyse), vendor/bot-x-ray (MIT, Commit e1c496f).
- Ergebnisse (Pfad, Skript, Commit): erster Commit auf main.
- Skeptiker-Ampel: – (keine Analyse)
- Entscheidungen nötig (Nutzer): keine.
- Offene Probleme: Bot-X-Ray-Tests und Domain-Erreichbarkeit noch nicht geprüft (im Projekt-Chat gesperrt) → Schritt S9 in Claude Code mit Umgebung polymarket.
- Nächster Schritt: S4 Cloud-Umgebung anlegen, dann S9.
- Für die Memory: Themenstand 0d S1–S3 erledigt, Gerüst (Teil von S9/S10) erledigt.

## Übergabe 2026-11-06 – S9 Prüf-Session (Claude Code, Umgebung Polymarket)
- Erledigt:
  1. Domains je einmal abgefragt (Skript src/collect/domaincheck.py, 06.11.2026). **Befund:** `data-api.polymarket.com/v1/leaderboard` ist abgeschaltet (410, Migration auf `/v2/`); `cdn.cboe.com` leitet per 307 auf `cdn-api.cboe.com`, das der Egress-Proxy sperrte (403). Der Nutzer gab `cdn-api.cboe.com` für die Umgebung frei; Nachtest 200. `api.binance.com` 451 ist die erwartete US-Sperre, der Spiegel `data-api.binance.vision` antwortet 200.
  2. `python -m pytest`: 4 Tests grün; mit den neuen tests/test_pnl_check.py 9 grün.
  3. vendor/bot-x-ray gelesen (Netz, Proxy, Broker, Server, MCP, arm.js nur gelesen, nie ausgeführt). Offline-Tests `BOTXRAY_DATA=<Repo>/data/botxray node scripts/test.js`: 28 von 28 grün (Pfad absolut gesetzt, damit vendor/ nicht beschrieben wird). vendor unverändert (`git diff` leer).
  4. MCP botxray verbunden, 6 Tools. Lauf gabagool22 siehe Befund unten.
  5. 8 Agenten und 5 Skills sind vorhanden und werden erkannt (Frontmatter gelesen; Agent- und Skill-Liste der Session).
  6. Dropbox-Connector verfügbar; nur Polymarket-Agenten.md gelesen.
- Ergebnisse (Pfad, Skript, Commit):
  - Domains (erster Lauf, vor der CBOE-Freigabe): data-api.polymarket.com 410 · gamma-api.polymarket.com 200 · clob.polymarket.com 200 (/time) · data-api.binance.vision 200 · api.binance.com 451 · api.exchange.coinbase.com 200 · api.kraken.com 200 · www.deribit.com 200 · api.elections.kalshi.com 200 · cdn.cboe.com Fehler (Redirect auf gesperrten Host) · api.nasdaq.com 200. Rohdaten: data/derived/domaincheck-2026-11-06.json; Nachtest cdn.cboe.com 200: data/derived/domaincheck-2026-11-06-cboe-nachtest.json.
  - MCP-Tools: strategy_status ok · strategy_scan ok (23 Märkte, 467 Kontrakte; nach CBOE-Freigabe) · live_gap_check ok (29 s; Korrelation Polymarket gegen Binance 0,84 bei 0 s, 0,03 bei 1 s; billigstes Paar nach Gebühren 1,024 $) · **reverse_engineer_wallet fehlgeschlagen** (410, auch mit Adresse und über `node scripts/xray.js`) · **whos_winning fehlgeschlagen** (410). Ursache: lib/polymarket.js nutzt `/v1/leaderboard` (Zeilen 34, 46, 211) und `/activity` ohne Version (Zeile 114), beide abgeschaltet. `/v2/activity` antwortet, hat aber ein anderes Schema (snake_case). scripts/doctor.js nicht ausgeführt; laut Code nutzt es ebenfalls v1.
  - gabagool22 (0x6031b6eed1c97e853c6e0f03ad3ce3529351f96d, Adresse aus vendor/lib/xray/index.js, gegen v2/leaderboard bestätigt): P&L-Teil mit eigenem Skript src/forensik/pnl_check.py aus v2/user-pnl, 06.11.2026. **[Ergebnis, vorläufig: skeptiker nicht eingesetzt]**

    | Kennzahl | docs/video-analyse.md | Skript |
    |---|---|---|
    | Gewinn | 865k $ | 865.309,54 $ (economic_pnl) |
    | Volumen | 71,4 Mio. $ | 71.404.827 $ (Feld volume_usdc; Feld volume: 144,82 Mio. $) |
    | Leaderboard-P&L | 813k $ | 812.993 $ (v2/leaderboard) |
    | Gewinn pro $ je Monat (Okt–Feb) | 2,1 → 1,9 → 1,6 → 1,1 → 0,8 % | 2,07 → 1,89 → 1,61 → 1,05 → 0,78 % |
    | Grüne Serie | 111 Tage, 31.10.–18.02., schlechtester Tag +2.467 $ | gleich mit `--streak-until 2026-02-18` (111 Tage, +2.467,28 $); ohne Schnitt 113 Tage bis 20.02., schlechtester Tag +170,79 $ |
    | Letzte Tage | +1.666, +171, −22 $ | +1.665,77 / +170,79 / −21,51 $ (19.–21.02.) |

    Dateien: data/derived/pnl-check-0x6031b6-2026-11-06.json und …-until-2026-02-18.json. Nicht reproduziert: alle Trade-basierten Zahlen (Paarkosten 96–99¢, Mengenbalance, Binance-Folgequote), weil der Trade-Teil von Bot X-Ray ausfällt und die v2-Anbindung fehlt. 0x8dxd und coinman2 nicht live nachgerechnet (nur die Vendor-Fixture-Tests, Stand 15.10.2026).
  - Vendor-Durchsicht ([Einschätzung], gelesen, nicht ausgeführt außer Tests): keine Signier-, Key- oder Order-Pfade; keine Telemetrie; Server nur auf 127.0.0.1 mit Header-Schutz; keine externen Skripte oder Schriften im Frontend; Schreibzugriffe nur nach BOTXRAY_DATA. Zwei **inaktive** Erweiterungspunkte mit dynamischem Import: `lib/brokers/<name>.js` (nur bei gesetztem BOTXRAY_BROKER und vorhandener Datei) und `lib/strategy/custom/*.js` (läuft in der Scan-Schleife; derzeit nur README.md). `lib/proxy.js` startet das Skript bei gesetztem HTTPS_PROXY einmal selbst neu. Kopie nicht gegen Upstream-Commit e1c496f verglichen (kein Zugriff in dieser Session).
  - Neu im Repo: src/collect/domaincheck.py, src/forensik/pnl_check.py, tests/test_pnl_check.py, polymarket-api-Skill um „API-Änderungen" ergänzt. Commit: Branch claude/s9-pruef-session-rbj8gx.
  - Umgebung: `cdn-api.cboe.com` zur Allowlist der Umgebung Polymarket hinzugefügt (Freigabe durch den Nutzer in der Session).
- Skeptiker-Ampel: nicht eingesetzt. Keine Edge-Aussage. Die gabagool22-Nachrechnung ist vorläufig, bis der skeptiker sie gesehen hat.
- Entscheidungen nötig (Nutzer): Umgang mit dem Vendor-Defekt. vendor bleibt laut CLAUDE.md unverändert. Vorschlag [Einschätzung]: eigene v2-Datenschicht in src/collect (passt zu S11) und Bot X-Ray nur als Referenz, MCP-Tools strategy_status/strategy_scan/live_gap_check weiter nutzen. Alternative: gepatchte Kopie außerhalb von vendor/ (mehr Pflegeaufwand, weicht vom Original ab).
- Offene Probleme:
  - v1-Abschaltung bricht reverse_engineer_wallet und whos_winning (beide ausgeführt, 410). convert_to_broker und doctor.js nutzen laut Code denselben Pfad, nicht ausgeführt. v2/activity-Paging und Namenssuche in v2 ungetestet.
  - Vendor-Live-Tests (test/live.test.js) nicht ausgeführt; Werkzeug-Analyse nennt 33 Tests, der Lauf ohne Live-Suite hat 28.
  - clob.polymarket.com nur über /time geprüft, /book nicht.
  - Memory nannte S4 als offen, die Umgebung Polymarket existiert und diese Session läuft darin.
- Nächster Schritt: S11 Daten-Agent (Reihenfolge laut Memory; Plan-Datei in dieser Session nicht gelesen): v2-Datenschicht in src/collect bauen (leaderboard, activity mit Paging und Duplikat-Schlüssel, user-pnl), mit Tests gegen die Vendor-Fixtures; danach Validierung der Video-Zahlen (G1).
- Für die Memory:
  - Themenstand: Phase 2 – S9-Prüfungen erledigt 2026-11-06 (Domains, Tests, MCP, Agenten/Skills, Dropbox) mit Befund v1-Abschaltung; offen S11.
  - Wallet-Register: gabagool22, Adresse 0x6031…f96d; P&L-Zahlen aus v2/user-pnl reproduziert (06.11.), Mechanismus (Trades) weiter offen.
  - Hypothesen-Register: keine Änderung.
  - Projektlog: 2026-11-06 S9-Prüf-Session: 11 Domains, pytest, Vendor-Tests 28/28, MCP; v1 der Data API abgeschaltet, Bot-X-Ray-Trade-Analyse defekt; gabagool22-P&L-Zahlen reproduziert; cdn-api.cboe.com freigegeben.
