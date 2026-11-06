# polymarket-agenten (P0010)
Forschungsprojekt: profitable Polymarket-Bots aus öffentlichen Daten rekonstruieren (Teil A) und Märkte finden, deren Preis von einer fairen Wahrscheinlichkeit abweicht (Teil B). Nur lesen und Papier-Trading.
Ziel des Nutzers: Forschung und Lernen; echtes Trading höchstens später, falls die Gates im Plan bestanden sind und er es ausdrücklich entscheidet.

## Kontext
- Video- und Werkzeug-Analyse: docs/video-analyse.md, docs/werkzeug-analyse.md
- Fortschritt im Repo: docs/PROGRESS.md (Übergabe-Blöcke)
- Projekt-Memory, Plan (Schritte S1–S25) und Bauteile liegen in Dropbox: /Apps/remotely-save/Mein Gehirn 4/projekte/Polymarket-Agenten/ (Polymarket-Agenten.md, Plan-2026-11-05.md). Lesen, wenn der Dropbox-Connector verfügbar ist.
- Der Nutzer arbeitet nur am iPad über Cloud-Sessions. Er merged Pull Requests in der GitHub-App.

## Grenzen
- Keine Private Keys, keine Wallet-Verbindung, keine Order-Endpunkte. Echtgeld erst nach ausdrücklicher Entscheidung des Nutzers (Gate G4).
- vendor/bot-x-ray ist fremder Code (MIT, Lewis Jackson): nicht ändern, nur nutzen und vergleichen. Nie `scripts/arm.js` ausführen.
- Ist eine Domain, ein Connector oder eine Datei nicht erreichbar: genau sagen, was fehlt, und stoppen. Nichts simulieren, raten oder erfinden.

## Technik
- Python 3.11+ (pandas, numpy, scipy, statsmodels, pyarrow, requests, pytest) für alles Eigene. Node nur für vendor/bot-x-ray.
- Code unter src/ (collect, forensik, pricing, paper). Import als `from src.collect import ...`.
- Rohdaten nach data/cache (nicht committen), Aggregate nach data/derived (Parquet; committen, wenn < 20 MB).
- Tests in tests/, ausführen mit `pytest`.

## Arbeitsregeln
- Jede Zahl in einem Bericht muss aus einem Skript im Repo reproduzierbar sein (Skript + Datum nennen).
- Zeitreihen: nie Information nach dem Entscheidungszeitpunkt verwenden. Train/Test strikt nach Datum trennen.
- Papier-Fills zum Ask plus Gebühr (Formel zum Datum), Ordertiefe beachten. Gleichgerichtete Positionen auf denselben Termin zählen als eine Wette.
- Nichts gilt als [Ergebnis] ohne Prüfung durch den Agenten skeptiker (Skill edge-check).
- Kennzeichnung in Berichten: [Fakt] mit Quelle, [Ergebnis] mit Skript, [Annahme], [Einschätzung].
- Berichte auf Deutsch, knapp. Code-Kommentare dürfen Englisch sein.

## Agenten, Skills, MCP
- Agenten in .claude/agents: daten, forensik, scout, kalibrierung, fairvalue, forecaster, skeptiker, chronist. Passende Teilaufgaben an sie delegieren.
- Skills in .claude/skills: polymarket-api, wallet-xray, edge-check, forecast-protokoll, uebergabe.
- MCP-Server botxray (Bot X-Ray, .mcp.json) für Vergleichsläufe: reverse_engineer_wallet, convert_to_broker, whos_winning, live_gap_check, strategy_scan, strategy_status.

## Session-Ende
- /uebergabe ausführen (Block an docs/PROGRESS.md, in der Antwort ausgeben, Memory aktualisieren, falls der Dropbox-Connector verfügbar ist).
- Branch pushen. Der Nutzer erstellt den PR und merged.
