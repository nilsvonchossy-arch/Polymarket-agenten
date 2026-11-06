# Video-Analyse: „I Reverse Engineered 3 Polymarket Bots That Made $4.3M"

Kopie aus Dropbox (projekte/Polymarket-Agenten/Video-Analyse-Bot-X-Ray-2026-11-05.md), Stand 05.11.2026. Maßgeblich ist die Dropbox-Fassung.

## Quelle und Abdeckung
- Video: Lewis Jackson (Kanal „Lewis Jackson Investing"), Premiere 20.10.2026. https://www.youtube.com/watch?v=LgarA3zdif4
- **Abdeckung ehrlich:** YouTube lieferte beim Abruf eine Bot-Schutzseite. Ton und Transkript waren nicht zugänglich. Ausgewertet wurden:
  1. Titel, Beschreibung und Kapitelmarken des Videos,
  2. die offizielle Begleitseite part-timequant.com/polymarket (abgerufen 05.11.2026),
  3. eine öffentliche Kopie des Tools „Bot X-Ray" mit drei Strategie-Dateien (github.com/loic0510/bot-x-ray-papier, MIT-Lizenz). Laut README liest das Tool für die drei Wallets dieselbe Trade-Stichprobe wie das Video, die Zahlen sollen also übereinstimmen.
- Was im Video nur gesprochen wird, aber nicht in diesen Quellen steht, fehlt hier.

## Kapitel
0:00 Intro · 1:21 Wie Polymarket funktioniert · 1:43 Die 3 „Kings" · 2:13 Bau von Bot X-Ray · 3:14 Die 3 Fragen · 3:32 King #1 · 4:59 Können oder Glück? · 6:01 Werbung (Strategien gratis) · 6:40 King #2 · 8:23 King #3 · 9:07 Odds · 10:04 Optionspreise · 10:45 „The Converter" · 12:00 Können von Glück trennen · 12:32 Ein Bot, der heute noch funktioniert · 13:37 Tools · 14:44 $500-Wettbewerb · 15:18 Ausblick

## Kernaussage
[Quelle] Drei Bots haben auf Polymarket zusammen über 4 Mio. $ verdient. Aus ihren öffentlichen Trades (laut Beschreibung rund 18 Mio.) lässt sich mit kostenlosen Daten und KI rekonstruieren, was sie tun, ob es Können oder Glück war und ob es nach Polymarkets Regeländerungen noch funktioniert. Zwei von drei haben aufgehört, einer (coinman2) handelt noch.

## Methode: die 3 Fragen (Bot X-Ray)
1. **Was macht der Bot?** Welche Märkte, kauft er beide Seiten, was kostet ihn ein Paar, verkauft er jemals, Binance-Reaktionstest (kauft er nach einer Bitcoin-Bewegung genau diese Seite?), P&L nach bezahltem Preis.
2. **Können oder Glück?** Grüne Tage, längste Gewinnserie und deren Münzwurf-Wahrscheinlichkeit, Sharpe, t-Statistik, Probabilistic Sharpe Ratio, schlechtester Tag, größter Drawdown.
3. **Funktioniert es noch?** Letzte 30/60/90 Tage gegen die Lebenszeit, Gewinn pro gehandeltem Dollar je Monat, Anteil der Gebühren am Gewinn.

Zusatz-Screens: „Who's winning now" (Top-Krypto-Verdiener nach Strategie getaggt und auf Glück geprüft), „Live gap" (sekündlich Binance gegen Polymarkets 15-Minuten-Markt), „Trade it with a broker" (Converter), Paper-Strategie, Claude-Anbindung per MCP (Tools u. a. reverse_engineer_wallet, convert_to_broker, whos_winning, live_gap_check).

## Die drei Bots

### 1. 0x8dxd – Speed-Trade (Latenz-Arbitrage)
[Quelle: Strategie-Datei 0x8dxd-speed-trade.md]
- Märkte: 15-Minuten-„Up or Down" auf Bitcoin, Ether, Solana, XRP.
- Regeln aus den Trades: Binance sekündlich beobachten. Bewegt sich Bitcoin in 10 s um mehr als 0,03 %, auf Polymarket die Seite der Bewegung kaufen (Up nach Anstieg, Down nach Fall) – in 79 % der Fälle (1.484 Käufe). Nur unter einem aus Binance abgeleiteten fairen Preis kaufen, im Schnitt 1,4¢ pro Aktie darunter. Den ganzen Markt über weiterkaufen, beide Seiten in ungleichen Mengen. Bis zum Ende halten.
- Der genutzte Verzug lag bei mehreren Sekunden, nicht bei den „100 ms" aus X-Threads: Folgequote 54 % innerhalb von 2 s, 58 % innerhalb von 4 s, 79 % innerhalb von 10 s.
- Beispielstunde 10.02.2026: 3.697 Trades in 12 Märkten, 81.229 $ eingesetzt, 86.977 $ zurück, +5.748 $.
- Bilanz: 2,17 Mio. $ Gewinn auf 90,8 Mio. $ Volumen (05.12.2025–25.03.2026; Leaderboard 2,05 Mio. $). 103 von 109 Handelstagen grün. Jeden Monat etwa 2,3–2,5 % des Volumens: Dez 322k, Jan 536k, Feb 772k, Mär 503k $. Ab 05.01. 322k $ Gebühren bezahlt.
- Ende: letzter voller Tag 25.03.2026 (−6.245 $), kurz vor der neuen Gebührenkurve am 30.03. Comeback 10.–25.08.2026: 3.438 Trades auf 567k $, −1.468 $, endgültig gestoppt.
- Heute: Live-Check 15.10.2026 – Polymarket bewegt sich in derselben Sekunde wie Binance. Restverzug < 1 s, nur mit Servern neben der Börse erreichbar.
- [KI-Erklärung] Edge = Informationsvorsprung durch einen schnelleren Referenzmarkt. Stirbt, sobald Gebühren die Marge fressen oder andere schneller sind.

### 2. gabagool22 – Paar-Trade (Complete-Set-Arbitrage)
[Quelle: gabagool22-pair-trade.md]
- Märkte: 15-Minuten-„Up or Down" auf Bitcoin und Ether. Jeder Markt zahlt genau einer Seite 1 $. Wer Up + Down zusammen unter 1 $ kauft, bekommt sicher 1 $.
- Regeln: In jedem Markt Up und Down in fast gleicher Menge kaufen (Beispiel 10.12.2025: 6.656 Up / 6.617 Down). Nur kaufen, wenn ein Paar unter 1 $ kostet – bezahlt wurden 96–99¢. Richtung ignorieren (nach großen Binance-Bewegungen folgte er nur in 51 % der Fälle: Münzwurf). Beide Seiten bis zum Ende halten.
- Beispielstunde: 10 von 10 Märkten im Plus (+9 bis +140 $), 31.196 $ rein, 31.799 $ zurück (+1,9 %).
- Bilanz: 865k $ auf 71,4 Mio. $ Volumen (30.10.2025–21.02.2026; Leaderboard 813k $). 111 grüne Tage in Folge (31.10.–18.02.), schlechtester Tag darin +2.467 $. Gewinn pro gehandeltem Dollar fiel jeden Monat: 2,1 → 1,9 → 1,6 → 1,1 → 0,8 %.
- Ende: 05.01.2026 Taker-Gebühren (1,56¢ pro Aktie bei 50¢). Um den 18.02.2026 entfernte Polymarket ohne Ankündigung die halbe Sekunde Taker-Verzögerung auf Krypto-Märkten. Diese Verzögerung hatte ruhenden Orders erlaubt, veraltete Preise zurückzuziehen; danach wurden sie von Schnelleren abgeholt. Bis 18.02. 5–12k $ pro Tag, dann +1.666, +171, −22 $ (21.02.). Stopp.
- Heute: Live-Check 15.10.2026 – Up + Down kosteten 98¢ bis 1,01 $ (Median 1,01 $), nach Gebühren nie unter 1 $ (günstigstes Paar 1,002 $).
- [KI-Erklärung] Der Bot war im Kern ein Liquiditätsgeber mit ruhenden Kauforders auf beiden Seiten. Sein Risiko war Adverse Selection: Gefüllt wird man genau dann, wenn der Preis gerade gegen einen läuft. Die 0,5-s-Verzögerung schützte davor; ohne sie kippt die Rechnung.

### 3. coinman2 – Optionspreis-Logik („der $1M-Bot")
[Quelle: coinman2-option-pricing.md]
- Märkte: „Ist Ether am Freitag über 2.600 $?" und ähnliche Kursschwellen-Märkte.
- 01.03.–21.04.2026: 7.900 Käufe, 0 Verkäufe. Hält jede Position bis zum Ende.
- Regeln: (1) Echte Wahrscheinlichkeit für „über X bis Datum" aus aktuellem Kurs und typischer Schwankung berechnen. (2) Die Seite kaufen, die unter dieser Wahrscheinlichkeit notiert. (3) Nur Seiten zwischen 20¢ und 95¢ – darunter verlor er Geld. (4) Nie verkaufen.
- P&L nach bezahltem Preis:

| Preis | Eingesetzt | Gewonnen | P&L |
|---|---|---|---|
| unter 5¢ | 4,8k $ | 0 % | −4,8k $ |
| 5–20¢ | 34k $ | 7 % | −13k $ |
| 20–80¢ | 419k $ | 65,4 % | +86k $ |
| 80–95¢ | 528k $ | 96,1 % | +42k $ |
| 95–99¢ | 165k $ | 99,4 % | +5k $ |

- Narben: ein Tag mit −145.694 $, −322k $ von Nov 2025 bis Feb 2026, −41k $ seit 01.09.2026 (−561 $ in den 30 Tagen bis 19.10.).
- Status: handelt noch (Stand Okt 2026).
- [KI-Rechnung, nicht belegt] Aus Titel (4,3 Mio. $) minus 0x8dxd und gabagool22 blieben rechnerisch rund 1,3 Mio. $ für coinman2.

## Regeländerungen von Polymarket
| Datum | Änderung | Wirkung |
|---|---|---|
| 05.01.2026 | Taker-Gebühren auf 15-Minuten-Krypto-Märkten (1,56¢/Aktie bei 50¢) | Margen von Paar- und Speed-Trade schrumpfen |
| ca. 18.02.2026 | 0,5-s-Taker-Verzögerung auf Krypto-Märkten entfernt, ohne Ankündigung | ruhende Orders werden abgeholt → gabagool22 stoppt am 21.02. |
| 30.03.2026 | neue Krypto-Gebührenkurve (1,75¢/Aktie bei 50¢; bei einer 10¢-Aktie steigt die Gebühr von 2 % auf 6,3 % des Trades) | 0x8dxd hört kurz davor auf |

[Fakt, coinperps.com, Stand 27.10.2026] Seit 30.03.2026 gelten Taker-Gebühren in fast allen Kategorien, Geopolitik ist gebührenfrei, Maker zahlen nichts. Sicherheit: pUSD (1:1 USDC-gedeckt) ersetzt 2026 USDC.e.

## Odds, Optionspreise und der „Converter"
- [Quelle] coinman2 behandelt einen Ja/Nein-Markt wie eine Option: Wahrscheinlichkeit aus Kurs und Volatilität, dann die zu billige Seite kaufen.
- [KI-Erklärung] „Kurs über X zum Zeitpunkt T" ist mathematisch eine digitale (binäre) Call-Option. Faire Ja-Wahrscheinlichkeit ≈ N(d2) mit d2 = [ln(S/X) − σ²·T/2] / (σ·√T), Drift auf kurzen Laufzeiten ≈ 0. Liegt der Ja-Preis deutlich darunter, ist „Ja" billig, liegt er darüber, ist „Nein" billig. Knackpunkt ist σ: realisierte Volatilität (Vergangenheit) gegen implizite (Optionsmarkt).
- [Quelle] Converter („Trade it with a broker"): übersetzt die Logik jedes Bots auf Märkte, die ein Broker anbietet (Optionen, Kalshi, Krypto-Börse, Aktienbroker, Futures), mit Regeln, Zahlen aus den echten Trades und dem, was dabei verloren geht (Tempo, Gebühren, Handelszeiten, Abrechnung). Beispiele: „über 47 $ bis Freitag" entspricht einem Call-Spread mit einem Strike Breite auf IBIT/ETHA; der Paar-Trade lässt sich nur auf Kalshi nachbauen; ein Spot-Kauf kann eine Ja/Nein-Auszahlung nicht kopieren.

## Die Strategie, die noch läuft (Paper-Loop in Bot X-Ray)
Alle 5 Minuten, nur auf Papier:
1. Alle „über Preis X bis Datum"-Kontrakte lesen: Kalshis Bitcoin-/Ether-Märkte (US und einige Länder) sowie Bitcoin-/Ether-ETF-Optionen (IBIT, ETHA) als Spreads mit einem Strike Breite.
2. Jeden Kontrakt aus aktuellem Kurs und realisierter Volatilität (letzte 2 und 7 Tage, 5-Minuten-Kurse) bewerten.
3. Die Seite kaufen, die nach Gebühren mindestens 3¢ zu billig ist, und nur bei Preisen von 20–95¢.
4. Überspringen, wenn Modell-Volatilität und Markt-Volatilität um mehr als Faktor 1,5 auseinanderliegen. Grund: Im Live-Check fand ein einfaches Modell in 92 % der Fälle ein „Schnäppchen" – meistens lag das Modell falsch.
5. Bis zum Ende halten, dann abrechnen.
Risikolimits beim späteren Echtbetrieb: 25 $ pro Trade, maximal 500 $ im Risiko, 100 $ pro Verfallstermin, 3 neue Trades pro Scan, keine neuen Trades nach 100 $ Tagesverlust; nur Limit-Orders; Scharfschalten nur selbst im Terminal, gilt 24 h.

## Datenquellen (öffentlich, ohne Key)
| Daten | Endpunkt |
|---|---|
| Täglicher P&L, Gebühren, Rebates, Volumen | data-api.polymarket.com/v2/user-pnl |
| Trades, Merges, Redeems | data-api.polymarket.com/activity |
| Leaderboard | data-api.polymarket.com/v1/leaderboard |
| Marktergebnisse | gamma-api.polymarket.com/markets |
| Live-Orderbuch | clob.polymarket.com/book |
| Bitcoin sekündlich | Binance (oder dessen Marktdaten-Spiegel) |
| Spot-Kurse | Coinbase, Kraken, Binance |
| Strategie-Märkte | Kalshi-Marktdaten, CBOE-Optionskurse (15 min verzögert) |

## Einordnung (KI-Einschätzung)
- **Funnel:** Der Prompt gibt es gegen E-Mail, dahinter eine bezahlte Community und ein Wettbewerb. Zahlen deshalb selbst reproduzieren statt übernehmen.
- **Survivorship-Bias:** Gezeigt werden die drei erfolgreichsten Wallets. Ähnliche Bots mit Verlust tauchen nicht auf.
- **„Funktioniert noch" ≠ „zuletzt profitabel":** coinman2 liegt seit September im Minus.
- **Longshot-Bias als Spur:** coinman2s Bucket-Tabelle zeigt, dass billige Kontrakte (< 20¢) systematisch verloren haben → Hypothese H1.
- **Edges sind kurzlebig:** Zwei von drei Strategien starben binnen Wochen an Regeländerungen. Jedes eigene System braucht einen „Still working?"-Monitor.

## Quellen
- https://www.youtube.com/watch?v=LgarA3zdif4 (Metadaten, abgerufen 05.11.2026)
- https://part-timequant.com/polymarket (abgerufen 05.11.2026)
- https://github.com/loic0510/bot-x-ray-papier (README, strategies/*.md; abgerufen 05.11.2026)
- https://www.coinperps.com/learn/polymarket-restricted-countries (Stand 27.10.2026)
