---
name: wallet-xray
description: Ablauf, um eine Polymarket-Wallet zu röntgen und einen Steckbrief zu schreiben. Nutzen bei jeder Wallet-Analyse.
argument-hint: <wallet-adresse oder username>
---
# Wallet röntgen: $ARGUMENTS
1. Auflösen: Username → Wallet über das Leaderboard. Name, Rang, Lebenszeit-P&L, Volumen.
2. Laden (volle Historie): täglicher P&L, alle Trades, Ergebnisse aller gehandelten Märkte. Lücken dokumentieren.
3. Merkmale, gesamt und je Monat:
   - Märkte und Kategorien nach Dollar-Anteil
   - Anteil Märkte mit beiden Seiten, Paarkosten (Median, 10 %, 90 %), Mengenbalance
   - Verkäufe je Kauf, Haltedauer, Merges/Redeems
   - Einstiegspreis-Verteilung und P&L je Preisband (<5, 5–20, 20–80, 80–95, 95–99, 99+ Cent)
   - Ordergrößen, Uhrzeiten, Abstand zum Marktende
   - bei Krypto: Lag-Profil zu Spot-Bewegungen (2/4/10 s)
   - Gebührenquote als Hinweis auf Maker oder Taker
4. Klassifizieren: speed, pair, maker, option-pricing, momentum, endphase, event-timing, copy, mixed, unklar. Mit Konfidenz und den 2–3 Zahlen, die es tragen. Prüfen, ob es über alle Monate gilt.
5. Können oder Glück: nach edge-check, nicht mit Münzwurf. Unabhängige Einheiten = Märkte bzw. Termine.
6. Funktioniert es noch? 30/60/90 Tage gegen Lebenszeit, Gewinn pro Dollar je Monat, Gebührenanteil, Verhalten um die Regeländerungen.
7. Abgleich mit Bot X-Ray (MCP reverse_engineer_wallet). Abweichungen erklären.

## Steckbrief-Vorlage (reports/wallets/<name>.md)
# <Name> (<Wallet>) – Stand <Datum>
**Urteil in einem Satz:** …
| Kennzahl | Wert | Skript |
## Mechanismus (5 Sätze, mit Zahlen)
## Belege je Monat
## Können oder Glück (edge-check-Ampel)
## Funktioniert es noch?
## Stärkste Gegenerklärung
## Abweichung zu Bot X-Ray
## Übertragbar für uns? (Markt, Tempo, Kapital, Recht)
