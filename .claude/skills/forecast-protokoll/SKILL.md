---
name: forecast-protokoll
description: Format und Regeln für Vorwärts-Prognosen zu Polymarket-Event-Märkten. Nutzen bei jeder Forecast-Runde und bei der Auswertung aufgelöster Prognosen.
---
# Forecast-Protokoll
## Regeln
- Nur Märkte, die nach dem Prognosezeitpunkt auflösen. Nie bereits aufgelöste Märkte (das Modell kennt Ausgänge womöglich aus dem Training).
- Reihenfolge: Auflösungskriterium lesen → Basisrate mit Quelle → aktuelle Lage → stärkstes Gegenargument → eigene Wahrscheinlichkeit → erst dann den Marktpreis abrufen.
- Mit Zeitstempel festschreiben (Datei committen bzw. in Dropbox speichern). Nachträglich nichts ändern; Korrekturen als neue Zeile.
- Höchstens 10 Märkte pro Runde, Kategorien mischen.

## Format (forecasts/<Datum>.md)
| ID | Zeit (UTC) | Markt (Slug/Link) | Auflösung bis | Kriterium kurz | Basisrate (Quelle) | Gegenargument | Eigene P(Ja) | Markt Ja-Mitte | Differenz | Konfidenz |

## Auswertung nach Auflösung
- Ausgang eintragen, Brier eigene Prognose gegen Markt, je Prognose und kumuliert.
- Ab 50 aufgelösten Prognosen: Kalibrierungskurve und Bootstrap-Intervall der Brier-Differenz.
