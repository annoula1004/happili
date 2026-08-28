**Verbindliche happili-Regeln:** Nur happiness / happy. Immer happili-Skala. Sprecher ist immer happili (immer klein). Fragen und Impulse stehen direkt im Text. Kein Buddy. Kein „happili ist nicht X – sondern Y“. Keine P2-Inhalte. Keine negative Identitätssprache. Kein „müssen”. „Kein Druck“ statt „No Pressure“. Warm, direkt, einfach, intuitiv.
**Stand:** 27.08.2026 | **Source of Truth:** 260626 happili Businessplan v5 Juni 2026 Final | **Status:** FINAL

# 18_D8_happili_Kalender

## 1. Feature-Code

**D8 – happili Kalender** MVP: **Ja** | Tier: **happili unlimited**

## 2. Kurzbeschreibung

Der happili Kalender verbindet deinen bestehenden Kalender mit happili. happili sieht deine festen Termine und plant deine Aufgaben realistisch um sie herum.

## 3. Warum D8 für happili so wichtig ist

Ohne Kalender-Wissen plant happili im luftleeren Raum. D8 verankert den happili-Tagesplan in der echten Realität der Nutzer:innen und verhindert, dass Aufgaben in Zeiten geplant werden, in denen eigentlich Meetings stattfinden.

## 4. Erklärung für Nutzer:innen

### Kurzfassung für App oder Tooltip

Verbindest du deinen Kalender mit happili, sieht happili deine Termine – und plant deine Aufgaben dort, wo wirklich Zeit ist. Kein doppeltes Eintragen, kein Termin-Chaos.

### Etwas ausführlicher für Website oder Social Content

> 
> Dein Kalender ist voll. Dein Tagesplan ist voll. Zwei Welten, die nichts voneinander wissen.
>
> **Der happili Kalender verbindet sie.**
>
> happili liest deine Termine und plant deine To-dos in die echten Lücken. Meetings als Blocker. Aufgaben in den freien Raum.
>
> Kein doppeltes Eintragen. Kein Überladen. Nur ein Plan, der zu deinem Alltag passt.
>
> **Du behältst deinen Kalender. happili arbeitet drumherum.** 🙃

### Langfassung für spätere Website-Erklärung

> Du hast deinen Kalender. Google, Apple oder Outlook. Mit Meetings, Arztterminen, Abgabefristen. Und du hast happili mit deinem Tagesplan.
>
> Zwei Welten. Bis jetzt.
>
> **happili Kalender verbindet sie.**
>
> Mit einer einfachen, sicheren Verbindung liest happili deine Termine. Deine festen Termine erscheinen als „Blocker" in deinem Tagesplan. happili erkennt: *„10–11 Uhr Termin, 14–15 Uhr Meeting."* Und plant deine To-dos in die echten Lücken.
>
> Kein doppeltes Eintragen. Kein versehentliches Überladen von vollen Zeitfenstern. Kein Plan, der gegen deinen Kalender läuft.
>
> **Du behältst deinen Kalender. happili arbeitet drumherum.**
>
> So wird aus einem vollen Tag ein machbarer Tag. Aufgeräumt und Reguliert.

## 5. Ziel und Nutzen

- Realistische Tagesplanung mit echten Zeitfenstern.
- Vermeidung von Doppelbuchungen und Überplanung.
- Überblick über fixe Termine + flexible Aufgaben in einer Ansicht.
- Weniger mentale Last: „Wann war nochmal der Termin?“
- Kein doppeltes Eintragen – einmal im Kalender, reicht.

## 6. Kern-Logik im MVP

- Read-Only-Verbindung zu Google Calendar, Apple Calendar, Outlook.
- Feste Termine werden als „Blocker“ im Tagesplan (D1) und Time-Blocking (D5) angezeigt.
- happili berücksichtigt diese Blocker bei der Tagesplanung.
- Keine Zwei-Wege-Synchronisation im MVP (kein Schreiben in den Kalender).
- Einfaches Setup: Kalender auswählen → verbinden → fertig (OAuth).

## 7. Spezifische Elemente / Details

- OAuth-Flow für sichere Verbindung.
- Termine werden visuell anders dargestellt als happili-Tasks (z.B. mit einem kleinen Kalender-Icon).

## 8. Wo D8 im MVP eingesetzt wird

- Im Hintergrund für D1 (Tagesplaner) und D4 (Wochenplaner).
- Visuell in D5 (Time-Blocking).

## 9. UX-Empfehlung für den MVP

- Der Verbindungs-Prozess muss extrem einfach sein (1-Klick OAuth).
- Klare Kommunikation, dass happili *nichts* im Kalender löscht oder ändert (Read-Only schafft Vertrauen).

## 10. Response-Logik von happili

- “Ich sehe, du hast von 14 bis 16 Uhr Termine. Ich habe deine Fokus-Aufgabe auf den Vormittag gelegt.”

## 11. Personalisierungsregeln

- happili lernt, ob Termine eher Stress (niedrige Skala danach) oder Energie bringen, und passt die Folge-Tasks an.

## 12. Dateninput

- Kalender-Events (Startzeit, Endzeit, Titel).

## 13. Datenoutput

- Blocker-Zeiten für den Planungs-Algorithmus.

## 14. Free / happili unlimited

- **happili free:** Gesperrt, als ausgegraute Kachel sichtbar mit Hinweis: „Mit happili unlimited: Kalender verbinden und Aufgaben um deine echten Termine herum planen.“
- **happili unlimited:** Voller Zugang.

## 15. Abhängigkeiten zu anderen Features

| Benötigt | Liefert an |
|------------------------------|------------------------------------------------------------------|
| (externe Kalender via OAuth) | D1 (happili Planner), D5 (Time-Blocking), D7 (happili Replanning) |

## 16. Nicht enthalten / bewusst ausgeschlossen

- Keine Zwei-Wege-Synchronisation (P2).
- Kein Kalender-Ersatz.
- Keine Meeting-Planung.
- Keine Einladungsfunktion.

## 17. Entscheidende Kernaussage

> Der happili Kalender sorgt dafür, dass dein happili-Plan und dein echter Kalender zusammenspielen und dein Tag aufgeräumt und strukturiert ist. Für mehr Entlastung und Entspannung im Alltag.
