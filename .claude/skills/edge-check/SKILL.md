---
name: edge-check
description: Prüfprotokoll, bevor ein Edge, eine Strategie oder eine Statistik als Ergebnis gilt. Laden bei jeder Bewertung von Gewinn, Trefferquote, Kalibrierung oder Können vs. Glück.
---
# Edge-Check – 10 Fragen
1. Erwartungswert nach Kosten: positiv nach Gebühr (Formel zum Datum) und Fill zum Ask inkl. Ordertiefe?
2. Unabhängige Einheiten: gezählt in Märkten bzw. Verfallsterminen, nicht in Trades oder Tagen? Gleichgerichtete Positionen auf denselben Termin = eine Wette.
3. Unsicherheit: Bootstrap-95-%-Intervall auf unabhängigen Einheiten. Liegt es über 0?
4. Schiefe: Gewinnt die Strategie oft wenig und verliert selten viel? Dann sind grüne Tage oder Trefferquote kein Beleg. Tail-Verluste ausweisen.
5. Out-of-sample: Regel im Trainingszeitraum gefunden, nur im Testzeitraum bewertet?
6. Lookahead: nur Information bis zum Entscheidungszeitpunkt (Preise, Volatilität, Auflösungsdaten)?
7. Selektion und Mehrfachtests: Wie viele Wallets, Varianten oder Parameter wurden probiert? Deflated Sharpe bzw. Bonferroni. Bei Leaderboard-Wallets den Selektionsbias nennen.
8. Kalibrierung: Brier und Kalibrierungskurve gegen den Marktpreis zur selben Zeit. Schlägt das Modell den Markt?
9. Konzentration: Anteil des größten Markts bzw. Termins am Gewinn unter 20 %?
10. Regime: Hält es über Regeländerungen, Monate und Volatilitätsphasen?

## Ausgabe
- Ampel grün/gelb/rot, je Frage ein Satz Begründung.
- Stärkste Gegenerklärung und der Test, der sie widerlegen würde.
- Nur bei Grün darf etwas als [Ergebnis] in Bericht oder Memory.
