# Werkzeug-Analyse: Bot X-Ray (Lewis Jackson)

Kopie aus Dropbox (projekte/Polymarket-Agenten/Werkzeug-Analyse-Bot-X-Ray-2026-11-05.md), Stand 05.11.2026. Maßgeblich ist die Dropbox-Fassung. Der analysierte Code liegt unter vendor/bot-x-ray (siehe vendor/bot-x-ray/HERKUNFT.md).

## Was geprüft wurde
- Begleitseite und Hilfeseite part-timequant.com/polymarket (05.11.2026). Der Installations-Prompt liegt hinter einer E-Mail-Abfrage.
- Der komplette Code der öffentlichen MIT-Kopie github.com/loic0510/bot-x-ray-papier (Commit e1c496f): rund 7.300 Zeilen Node.js ohne externe Abhängigkeiten. Copyright laut NOTICE: Lewis Jackson. Nur gelesen, nicht ausgeführt.
- Die Paper-Ergebnisse dieser Kopie (GitHub Actions alle 10 Minuten seit 24.10.2026), selbst nachgerechnet aus papier/strategy/book.json.

## Aufbau
| Teil | Datei | Was es tut |
|---|---|---|
| Datenschicht | lib/polymarket.js, lib/prices.js | Leaderboard, Trades (activity) mit Paging, täglicher P&L (user-pnl v2), Marktergebnisse (Gamma), Orderbuch; Binance 1 s mit Spiegel data-api.binance.vision, Coinbase/Kraken als Ersatz |
| Wallet-Röntgen | lib/xray/*.js | P&L-Serie, Stopp-Erkennung, Regeländerungs-Marker, Verhalten aus einer Trade-Stichprobe, Können vs. Glück |
| Klassifikation | lib/xray/index.js `classify` | feste Regeln: speed, pair, maker, options, updown, levels, sports, other |
| Scout | lib/leaderboard.js | Top 5–50 nach Gewinn (Standard: Kategorie Krypto), Tag aus den letzten 3 Stunden bzw. letzten 500 Trades |
| Live gap | lib/live.js | absichtlich naives Modell gegen 15-Min-Markt, $10-Paper-Trades |
| Strategie | lib/strategy/*.js | coinman2-Logik auf Kalshi (US) und IBIT/ETHA-Optionsspreads, Paper |
| Converter | lib/convert.js | 27 Umrechnungen Bot → Broker, teils fertig, teils als Prompt für Claude |
| MCP-Server | scripts/mcp.js | 6 Tools: reverse_engineer_wallet, convert_to_broker, whos_winning, live_gap_check, strategy_scan, strategy_status |
| Tests | test/ | 33 Tests, P&L-Serien der drei Video-Wallets als Fixtures |

Sicherheitscheck: nur öffentliche Datenhosts (Polymarket, Binance, Coinbase, Kraken, Kalshi, CBOE, Nasdaq), Server nur auf localhost, keine Telemetrie gefunden, Echtgeld nur nach manuellem Scharfschalten im Terminal.

## Was für uns wertvoll ist
1. **Fertige Datenschicht:** Endpunkte, Paging-Logik für Trades inkl. Duplikat-Schlüssel, Gewinnerermittlung, Gebührenformeln (vor 30.03.2026 `0,25 · (p(1−p))²`, danach `0,07 · p(1−p)`; Kalshi `0,07 · p(1−p)`).
2. **Validierungsbasis für Gate G1:** Stichprobenfenster des Videos (VIDEO_SAMPLES) und P&L-Serien der drei Wallets als Fixtures.
3. **Messideen:** Binance-Reaktionstest mit Lag-Profil (2/4/10 s), Paarkosten und Mengenbalance, P&L nach bezahltem Preis, Gebührenquote als Maker/Taker-Indikator, Regeländerungen als Marker.
4. **Pricing-Bausteine:** Digitale Option, Call-Spread, Rückrechnung der impliziten Vola aus einer Strike-Leiter (`fitVol`), Vola-Filter.
5. **MCP-Server:** Claude Code kann das Tool direkt als Werkzeug nutzen.

## Schwächen
1. **Mechanismus-Urteil auf winziger Stichprobe:** „What it does" liest rund 3.000 Trades; für 0x8dxd und gabagool22 jeweils genau eine Stunde (10.02.2026 bzw. 10.12.2025). Die volle Historie fließt nur als täglicher P&L ein.
2. **„Prices it like an option" ist ein Etikett, kein Beweis:** coinman2 bekommt das Tag über Marktanteil und fehlende Verkäufe. Ob seine Käufe dort lagen, wo ein Optionsmodell „billig" sagt, prüft der Code nicht.
3. **Skill-vs-Luck-Statistik mit Denkfehlern:** Münzwurf-Nullhypothese passt nicht zu schiefen Auszahlungen; Serien-Wahrscheinlichkeit 2^−L ignoriert die Suche nach der längsten Serie; Scout ohne Korrektur für Selektion und Mehrfachtests; Sharpe auf Dollar-P&L ohne Kapitalbasis.
4. **Einfaches Fair-Value-Modell:** lognormal, flache realisierte Vola, kein Smile, keine Sprünge/Termine. „Erreicht X bis Datum" wäre als Digital falsch bepreist (Barrier).
5. **Paper-Strategie läuft nicht auf Polymarket:** Kalshi (≤ 30 h) und IBIT/ETHA-Optionen.
6. **Zu freundliche Papier-Simulation:** Fills zum besten Ask ohne Ordertiefe; bis zu 4 gleichgerichtete Positionen pro Termin wie unabhängige Wetten behandelt.
7. **Nur Krypto.**
8. **Lokale App** mit Browser-Oberfläche; in Cloud-Sessions nur CLI und MCP.
9. **Lieferkette:** Updates kommen von part-timequant.com/kit – vor jedem Update den Diff lesen.

## Eigene Nachrechnung: Paper-Track-Record der Kopie (24.10.–04.11.2026)
| Kennzahl | Wert |
|---|---|
| Abgerechnete Trades | 51 (50 Kalshi, 1 Optionen) |
| Gewonnen | 30 (59 %) |
| Gewinn/Verlust | −160,60 $ auf 1.275 $ Einsatz (−12,6 %) |
| Vom Modell erwartet | +125,84 $ |
| Ø Modell-Wahrscheinlichkeit der gekauften Seite | 69 % |
| Ø Kaufpreis (Ask) | 63¢ |
| Brier-Score Modell / Marktpreis | 0,158 / 0,149 (niedriger = besser) |
| Unabhängige Verfallstermine | 20, davon 8 im Plus |
| Modell-Vola ÷ Markt-Vola (Median) | 0,82 |

[Einschätzung] Das Modell war überzuversichtlich, der Marktpreis lag näher an der Wahrheit. Ursache passt zur Konstruktion (realisierte Vola meist unter der eingepreisten). Mit 20 unabhängigen Terminen statistisch noch dünn → Hypothese H4.

## Empfehlung
Als Steinbruch und Referenz nutzen, nicht als Fundament. Übernehmen: Datenschicht, Fixtures, Messideen, `fitVol`, MCP. Neu bauen: volle Trade-Historie, direkter Test der coinman2-These, Edge-Test über Erwartungswert und Bootstrap mit Deflated Sharpe, Vola mit Smile, Korrelation pro Termin, Ordertiefe, Kalibrierung gegen den Marktpreis, Kategorien außerhalb von Krypto.
