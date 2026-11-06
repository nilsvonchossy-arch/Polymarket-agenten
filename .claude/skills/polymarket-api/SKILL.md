---
name: polymarket-api
description: Wissen zu Polymarkets öffentlichen Daten-Endpunkten, Paging, Gebührenformeln und Fallstricken. Laden, sobald Polymarket-, Kalshi- oder Spot-Daten geholt oder Gebühren gerechnet werden.
---
# Polymarket-Daten
Stand 05.11.2026. Quelle: vendor/bot-x-ray/lib/polymarket.js (MIT). Vor Nutzung gegen die aktuelle Doku prüfen; Ergebnisse aus Phase 1 hier ergänzen.

## Endpunkte (ohne Key)
| Zweck | Aufruf |
|---|---|
| Leaderboard | data-api.polymarket.com/v1/leaderboard?category=CRYPTO&timePeriod=MONTH&orderBy=PNL&limit=50 (timePeriod WEEK/MONTH/ALL; Filter user=<wallet> oder userName=<name>) |
| Wallet auflösen | Leaderboard mit userName=<name> → proxyWallet |
| Täglicher P&L inkl. Gebühren und Rebates | data-api.polymarket.com/v2/user-pnl?user_address=<wallet>&interval=all&fidelity=1d |
| Trades, Merges, Redeems | data-api.polymarket.com/activity?user=<wallet>&limit=500&start=<s>&end=<s>&sortBy=TIMESTAMP&sortDirection=DESC |
| Markt und Ergebnis | gamma-api.polymarket.com/markets?slug=<slug>&closed=true (outcomes, outcomePrices, clobTokenIds als JSON-Strings) |
| Orderbuch | clob.polymarket.com/book?token_id=<id> (alle Stufen auswerten, nicht nur die beste) |
| Preisverlauf | in Phase 1 klären und hier ergänzen |

## Paging für activity
- Fenster rückwärts schieben: end = ältester Zeitstempel der Seite; haben alle Zeilen denselben Zeitstempel, end = ältester − 1.
- Duplikate über den Schlüssel transactionHash|asset|type|size|side entfernen. Seiten überlappen an der Grenzsekunde; identische Zeilen innerhalb einer Seite sind echt.
- Stopp, wenn eine Seite weniger als 500 Zeilen oder nichts Neues liefert.

## Gebühren (Taker; Maker zahlen nichts)
- Krypto bis 29.03.2026: 0,25 · (p·(1−p))² pro Aktie (auf 15-Minuten-Märkten seit 05.01.2026).
- Ab 30.03.2026: 0,07 · p·(1−p) pro Aktie; laut coinperps (27.10.2026) in fast allen Kategorien, Geopolitik gebührenfrei.
- Kalshi: 0,07 · n · p·(1−p), auf den Cent aufgerundet.
- Immer die Formel zum Datum des Trades verwenden.

## Regeländerungen (Marker für Charts und Analysen)
05.01.2026 Taker-Gebühren 15-Min-Krypto · ca. 18.02.2026 0,5-s-Taker-Verzögerung entfernt · 30.03.2026 neue Gebührenkurve.

## Fallstricke
- api.binance.com sperrt US-IPs → data-api.binance.vision (Spiegel), Coinbase oder Kraken nutzen.
- Up/Down-Slugs: <coin>-updown-<5m|15m|1h|4h>-<start-unix>.
- Gamma markiert Märkte verzögert als closed. Gewinner erst, wenn closed=true und ein Ausgang über 0,9 notiert.
- Zeitstempel in Sekunden, UTC.
- Höflich abfragen: Pausen, Retries mit Backoff, Cache.
