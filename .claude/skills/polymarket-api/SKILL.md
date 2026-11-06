---
name: polymarket-api
description: Wissen zu Polymarkets öffentlichen Daten-Endpunkten, Paging, Gebührenformeln und Fallstricken. Laden, sobald Polymarket-, Kalshi- oder Spot-Daten geholt oder Gebühren gerechnet werden.
---
# Polymarket-Daten
Stand 05.11.2026. Quelle: vendor/bot-x-ray/lib/polymarket.js (MIT). Vor Nutzung gegen die aktuelle Doku prüfen; Ergebnisse aus Phase 1 hier ergänzen.

## Endpunkte (ohne Key)
| Zweck | Aufruf |
|---|---|
| Leaderboard | **v1 abgeschaltet (410, Stand 06.11.2026), siehe „API-Änderungen".** Neu: data-api.polymarket.com/v2/leaderboard?category=CRYPTO&timePeriod=MONTH&orderBy=PNL&limit=50 |
| Wallet auflösen | Namens-Filter in v2 noch nicht getestet. Für Adresse → Name/Rang: v2/leaderboard?user=<wallet>&timePeriod=ALL |
| Täglicher P&L inkl. Gebühren und Rebates | data-api.polymarket.com/v2/user-pnl?user_address=<wallet>&interval=all&fidelity=1d (läuft, 06.11.2026) |
| Trades, Merges, Redeems | **/activity ohne Version abgeschaltet (410).** Neu: data-api.polymarket.com/v2/activity?user=<wallet>&limit=500&start=<s>&end=<s>&sortBy=TIMESTAMP&sortDirection=DESC (Paging noch nicht getestet) |
| Markt und Ergebnis | gamma-api.polymarket.com/markets?slug=<slug>&closed=true (outcomes, outcomePrices, clobTokenIds als JSON-Strings) |
| Orderbuch | clob.polymarket.com/book?token_id=<id> (alle Stufen auswerten, nicht nur die beste) |
| Preisverlauf | in Phase 1 klären und hier ergänzen |

## API-Änderungen (getestet 06.11.2026, Skripte: src/collect/domaincheck.py, src/forensik/pnl_check.py)
- [Fakt] data-api v1 ist abgeschaltet: `/v1/leaderboard` und `/activity` antworten 410 `{"error":"Data API v1 has been retired","migration":"https://data-api.polymarket.com/v2/"}`. Der Vendor-Code vendor/bot-x-ray (lib/polymarket.js Zeilen 34, 46, 114, 211; scripts/doctor.js) nutzt sie noch → Bot X-Ray scheitert an `reverse_engineer_wallet` und `whos_winning`.
- [Fakt] `/v2/leaderboard` → 200. Antwort: `{"data":[{rank,user_id,pnl,volume,user_name,...}],"pagination":{limit,offset,has_more,next_cursor}}`. Mit `user=<wallet>` kommt `data` als Objekt (`user_id,pnl,volume,rank_pnl,rank_volume,user_name`). Die Filter `user_id=` und `user_address=` wurden ignoriert (Top-Liste).
- [Fakt] `/v2/activity` → 200, Felder in snake_case (u. a. proxy_wallet, timestamp, condition_id, type, size, usdc_size, transaction_hash, price, token_id, side, outcome_index, title). Alt: conditionId, usdcSize, transactionHash, asset. Der Duplikat-Schlüssel unten muss darauf angepasst werden.
- [Fakt] `/v2/user-pnl` hat zwei Volumenfelder: `volume` (gabagool22: 144,82 Mio. $, entspricht dem Leaderboard-Volumen) und `volume_usdc` (71,40 Mio. $, entspricht der „71,4 Mio." der Video-Analyse). Beim Vergleichen immer das Feld nennen.
- [Fakt] cdn.cboe.com leitet per 307 auf cdn-api.cboe.com weiter; beide Hosts müssen in der Umgebungs-Allowlist stehen (cdn-api.cboe.com am 06.11.2026 ergänzt).
- Noch offen: Paging-Parameter von /v2/activity, Namenssuche in v2, Preisverlauf.

## Paging für activity (altes Schema, vor Anpassung an v2 prüfen)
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
