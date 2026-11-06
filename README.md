# polymarket-agenten

Forschungsprojekt (P0010): KI-Agenten, die profitable Polymarket-Bots aus öffentlichen Daten rekonstruieren und Märkte mit falschen Odds finden. Nur öffentliche Daten und Papier-Trading.

## Aufbau
| Ordner | Inhalt |
|---|---|
| `.claude/agents/` | 8 Subagenten: daten, forensik, scout, kalibrierung, fairvalue, forecaster, skeptiker, chronist |
| `.claude/skills/` | 5 Skills: polymarket-api, wallet-xray, edge-check, forecast-protokoll, uebergabe |
| `src/` | eigener Python-Code: collect, forensik, pricing, paper |
| `tests/` | pytest |
| `vendor/bot-x-ray/` | Bot X-Ray von Lewis Jackson (MIT), unverändert, als Referenz und MCP-Server |
| `docs/` | Video- und Werkzeug-Analyse, `PROGRESS.md` mit Übergabe-Blöcken |
| `reports/`, `forecasts/` | Berichte, Steckbriefe, Prognosen |
| `data/` | `cache/` (nicht im Repo), `derived/` (Aggregate) |

## Arbeiten
Cloud-Session in Claude Code mit diesem Repo und der Umgebung `polymarket` starten. Plan, Schritte und Memory liegen in Dropbox unter `projekte/Polymarket-Agenten/`. Jede Session endet mit `/uebergabe`.

## Lizenzen
`vendor/bot-x-ray` steht unter MIT-Lizenz (Copyright Lewis Jackson), siehe `vendor/bot-x-ray/LICENSE` und `NOTICE`.
