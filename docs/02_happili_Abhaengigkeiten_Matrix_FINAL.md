# 02_happili_Abhaengigkeiten_Matrix

**Stand:** 27.08.2026
**Source of Truth:** 260626 happili Businessplan v5 Juni 2026 Final
**Status:** FINAL

## Zweck dieses Dokuments

Dieses Dokument zeigt, wie die MVP-Features logisch zusammenhängen.
Es hilft dabei,

- Überschneidungen zu vermeiden
- User Flows später sauber zu bauen
- Entwicklungsreihenfolgen sinnvoll zu planen
- Review-Aufwand zu reduzieren

## Leselogik

- **Benötigt** = Was dieses Feature braucht, um sinnvoll zu funktionieren
- **Liefert an** = Welche anderen Features dieses Feature mit Daten, Struktur oder Auslösern versorgt

## Kern-Matrix

| Code | Feature | Benötigt | Liefert an | Hinweis |
| --- | --- | --- | --- | --- |
| H1 | happili-Skala | keine harte Vorbedingung | A1, A1b, H2, H3, D1, E1, E3, N1, G1 | Das Herzstück. Ohne H1 verliert happili den roten Faden. |
| H2 | happili Entscheidungs-Coach | H1 | A1b, D6 | Nutzt die Logik der happili-Skala für Optionen und Zukunftsprognosen. |
| H3 | happili Kurve | H1 | A1b, D1 | Zeigt Entwicklungen über Zeit. Braucht verlässliche H1-Daten. Übernimmt die Funktion des gestrichenen A5. |
| A1 | Daily Check-in + Daily Review | H1, optional D11 | A1b, A2, A3, A4, D1, D3, E1, E2, N1, G1 | Täglicher Haupt-Input für Stimmung, Fokus und Entlastung. |
| A1b | Reviews | A1, H1, H3, A2 | D4, D6, E5, N1 | Verdichtet Daily-Daten zu Wochen-, Monats-, Quartals- und Jahreslogik. Enthält auch den Sonntags-Übergang zur neuen Woche. **Bezieht die Nutzung von A2 (happili SOS) mit ein: Häufigkeit, Auslöser, Entwicklung, Muster.** |
| A2 | happili SOS | D11 (Spracheingabe) | A1b | Standalone. Jederzeit erreichbarer Button, unabhängig von Check-in/Check-out. Direktes Einsprechen möglich. Löst keine anderen Features aus, liefert aber Nutzungsdaten an die Reviews. |
| A3 | happili Breath | keine harte Vorbedingung | E1, E2, N1 | Regulations-Feature, auch standalone untertags nutzbar. |
| A4 | happili Journaling | optional D11 | A1b | Sortiert Gedanken und liefert Textmaterial für spätere Verdichtung. Auch standalone untertags nutzbar. |
| D1 | happili Planner | H1, A1, D3, optional D8, optional D11 | D2, D4, D5, D7, N1, E1 | Zentrale Planlogik des Organize-Bereichs. Für ALLE Lebensbereiche (Arbeit, Haushalt, Familie, Freizeit). |
| D2 | happili Prio | D1, H1, A1 | D3, N1 | Fokus-Helfer für den nächsten sinnvollen Schritt. |
| D3 | happili To-do-Ranking | A1, H1, optional D11 | D1, D2, N1 | Sortiert Aufgaben nach Wirkung, Entlastung und Relevanz. |
| D4 | happili Wochenplan-Generator | A1b, D1, D6 | E5, N1 | Übersetzt Ziele und Rückblick in einen Wochenrahmen. |
| D5 | happili Time-Blocking | D1, optional D8 | D7, N1 | Visualisiert den Plan im Tagesverlauf. |
| D6 | happili Ziel-Kompass | A1b | D1, D4 | Verbindet Ziele aus Reviews mit konkreten Aufgaben. |
| D7 | happili Replanning | D1, D5, optional D8 | N1 | Reagiert auf Realität statt auf Idealplan. |
| D8 | happili Kalender | externe Kalenderdaten | D1, D5, D7, N1 | Macht Planung realistischer. |
| D11 | happili Voice | Spracheingabe | A1, A2, A4, D1, D2, D3, N1 | Komfort-Input-Layer, kein eigenes Zielsystem. In happili free: 2x täglich + A2-Button. |
| E1 | happili Morning | H1, A1, A3, D1 | N1 | Nutzt Morning-Check-in, Regulation und Tagesstruktur. |
| E2 | happili Relax | A1, A3, A4 | N1 | Verknüpft Tagesabschluss, Regulation und Runterfahren. |
| E3 | happili Moment | H1, A1, D1 | N1 | Kleine Impulse mit Kontext statt generischer Pushes. |
| E4 | happili Übersicht | A1, E1, E2 | E5, G1 | Baut auf wiederholtem Verhalten auf. |
| E5 | happili Sunday Review | A1b, D4, N1 | D4, D6 | Übergangsritual zwischen Rückblick und neuer Woche. |
| N1 | happili Reminder | H1, A1, D1, optional D8, E1, E2, E5 | alle Nutzer-Loop-Features | Erinnerungsklammer des MVP. Kein Spam, sondern Timing mit Sinn. Für alle Lebensbereiche. |
| G1 | happili Level-up | A1 (Check-in + Check-out), A2/A3/A4 (Self-Care) | A1b, E3 | Der Tages-Ring bündelt die tägliche Nutzung. Kein Abstieg, kein Druck, kein Ranking. |

## Neue Linie in dieser Version

**A2 → A1b.** Die Nutzung des SOS-Buttons fließt in die Reviews ein: Wie oft wurde der Button betätigt und warum? Gibt es Entwicklungen – Zunahme oder Abnahme der Nutzung? Sind Muster zu erkennen?

## Welle 1: wichtigste Entwicklungsreihenfolge

### Reihenfolge aus Produktsicht

1. H1 – ohne happili-Skala fehlt die zentrale Logik
2. A1 + A1b – täglicher und periodischer Nutzungsrhythmus
3. D1 – Alltagsergebnis und spürbarer Nutzen
4. N1 – Rückkehr- und Umsetzungsmechanik

### Danach sinnvoll

5. D3
6. D2
7. A3
8. A4
9. A2 (happili SOS, standalone)
10. E1 / E2 / E5
11. D4 / D5 / D6 / D7 / D8
12. H2
13. H3
14. D11
15. E3 / E4 / G1

## Engste Kopplungen

### Besonders eng verbunden

- H1 ↔ A1
- A1 ↔ A1b
- A1 ↔ D1
- D1 ↔ N1
- A1b ↔ D6 ↔ D4 ↔ E5
- D11 ↔ A1 / A2 / D1 / A4
- A2 ↔ A1b (SOS-Nutzung im Review)
- A1 + A2/A3/A4 ↔ G1 (Tages-Ring)

Diese Gruppen sollten bei der späteren User-Flow-Erstellung gemeinsam gedacht werden.

## Was das für die nächsten Schritte bedeutet

### Vor User Flows zuerst final prüfen

1. H1 happili-Skala
2. A1 + A1b Daily Check-in / Daily Review / Reviews
3. D1 happili Planner
4. N1 happili Reminder

Wenn diese vier sauber sind, werden die User Flows deutlich schneller und stabiler.

### Wichtige Abgrenzung

Diese Matrix beschreibt logische Produkt-Abhängigkeiten.
Sie ersetzt nicht:

- technische API-Abhängigkeiten
- Datenbankmodellierung
- Screen-by-Screen-Flows
- Edge-Case-Handling

Diese Themen kommen erst nach den final geprüften Feature-Dokumenten.
