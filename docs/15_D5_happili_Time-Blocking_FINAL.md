**Verbindliche happili-Regeln:** Nur happiness / happy. Immer happili-Skala. Sprecher ist immer happili (immer klein). Fragen und Impulse stehen direkt im Text. Kein Buddy. Kein „happili ist nicht X – sondern Y“. Keine P2-Inhalte. Keine negative Identitätssprache. Kein „müssen”. „Kein Druck“ statt „No Pressure“. Warm, direkt, einfach, intuitiv.
**Stand:** 27.08.2026 | **Source of Truth:** 260626 happili Businessplan v5 Juni 2026 Final | **Status:** FINAL

# 15_D5_happili_Time-Blocking

## 1. Feature-Code

**D5 – happili Time-Blocking** MVP: **Ja** | Tier: **happili unlimited**

## 2. Kurzbeschreibung

D5 visualisiert deinen Tagesplan als Block-Ansicht: Fokus-Zeit, Pausen, Routinen – auf einen Blick. Kein Kalender-Chaos, sondern eine klare, farbige Darstellung deines Tages.

## 3. Warum D5 für happili so wichtig ist

Menschen überschätzen oft, wie viel Zeit sie an einem Tag haben. D5 macht Zeit visuell greifbar und verhindert so die typische Überplanung, die zu abendlichem Frust führt.

## 4. Erklärung für Nutzer:innen

### Kurzfassung für App oder Tooltip

Sieh deinen Tag als farbige Blöcke. Fokus-Zeit, Pausen, Routinen – alles auf einen Blick. So fühlt sich Planung nicht wie Arbeit an, sondern wie Orientierung.

### Etwas ausführlicher für Website oder Social Content

Ein typischer Kalender zeigt dir einen leeren Raster und überlässt dir das Denken. Das happili Time-Blocking macht das Gegenteil: Statt Termin-Zeilen siehst du deinen Tag als farbige Blöcke. Lila = Fokus-Zeit. Grün = Pause. Blau = Routine. Gelb = Freizeit.

### Langfassung für spätere Website-Erklärung

Auf einen Blick erkennst du, wie dein Tag strukturiert ist – und ob er zu voll ist. Du kannst Blöcke per Drag & Drop verschieben, verlängern, verkürzen. happili kommentiert, wenn es zu viel wird: „Du hast heute 9 Stunden Fokus-Blöcke – soll ich etwas auf morgen verschieben?“ happili Time-blocking basiert auf deinem happili-Tagesplan und optional deinem happili-Kalender. Es ist die visuelle Übersetzung deines Plans – gemacht für Menschen, die mehr Struktur im Alltag benötigen und dadurch ruhiger werden können.

## 5. Ziel und Nutzen

- Planung sichtbar und greifbar machen.
- Überblick behalten ohne Kalender-Stress.
- Fokus-Blöcke bewusst vom Rest abgrenzen.
- Leichtes Verschieben bei Planänderungen
- Überlastung visuell sofort erkennen.

## 6. Kern-Logik im MVP

- Einfache Block-Darstellung des Tages (Zeitstrahl).
- Farbcodierung: Fokus (Lila), Pausen (Grün), Routinen (Blau), Freizeit (Gelb).
- Blöcke basieren auf D1 (Tagesplaner) und optional D8 (Kalender).
- Blöcke lassen sich via Drag & Drop verschieben.
- Verbindung zu D7 (happili Replanning): happili erkennt Überlastung.

## 7. Spezifische Elemente / Details

- Vertikaler Zeitstrahl (wie ein Kalender, aber weicher im Design).
- Blöcke schnappen an 15-Minuten-Rastern ein.

## 8. Wo D5 im MVP eingesetzt wird

- Als alternative Ansicht (Toggle) im Tagesplaner (D1).

## 9. UX-Empfehlung für den MVP

- Keine überladenen Text-Details in den Blöcken, nur das Hauptthema.
- Visuelle Warnung (z.B. roter Rand), wenn sich Blöcke überschneiden.

## 10. Response-Logik von happili

- Warnend, aber freundlich: “Achtung, du hast keine Pausen-Blöcke zwischen 10 und 15 Uhr. Soll ich einen 15-Minuten-Block einfügen?”

## 11. Personalisierungsregeln

- Passt die Block-Längen an die in den Anmeldefragen definierte Aufmerksamkeitsspanne an (falls erhoben).

## 12. Dateninput

- Tagesplan (D1).
- Kalender-Events (D8).

## 13. Datenoutput

- Visuelle Struktur.
- Trigger für D7 (Replanning), wenn Blöcke verschoben werden.

## 14. Free / happili unlimited

- **happili free:** Gesperrt, als ausgegraute Kachel sichtbar mit Hinweis: „Mit happili unlimited: Dein Tag in Blöcken – Fokus, Pausen, Routinen auf einen Blick.“
- **happili unlimited:** Voller Zugang.

## 15. Abhängigkeiten zu anderen Features

| Benötigt | Liefert an |
|-----------------------------------------------------------|----------------------------------------|
| D1 (happili Planner), D8 (happili Kalender - optional) | D7 (happili Replanning), N1 (happili Reminder) |

## 16. Nicht enthalten / bewusst ausgeschlossen

- Kein voller Kalender mit Termindetails.
- Kein Stundenplan-Tool.
- Keine Meeting-Planung.

## 17. Entscheidende Kernaussage

> Dein happili Time-Blocking macht aus deinem Tag eine visuelle strukturierte Übersicht für mehr Ruhe im Alltag.
