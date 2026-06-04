# happili – MVP-Spezifikation (Vorlage)

## 1. MVP-Ziel
> *[Dein Ziel in einem Satz – z.B.: „Ein funktionierender täglicher Check-in mit Verlauf, den 50 Tester über 30 Tage nutzen."]*

---

## 2. P1-Features (Must-Have für MVP)

| # | Feature | Beschreibung |
|---|---------|-------------|
| 1 | **Registrierung & Onboarding** | Name, E-Mail, Passwort. 5 Frage-Blöcke zu Lebensbereichen, Symptomen, Erfahrungen & Zielen. Nutzer gibt Begleiter einen Namen. |
| 2 | **Täglicher Check-in** | Kern-Feature. Eine Frage: „Wie happy fühlst du dich heute? 1–10". Optional: ein Satz als Notiz. |
| 3 | **Happiness-Verlauf** | 7-Tage- & 30-Tage-Ansicht als Liniendiagramm. Einfach, visuell. |
| 4 | **Priorisierte To-do-Liste** | Aus dem Check-in abgeleitet: Vorschläge für den Tag. Editierbar, abhakbar. |
| 5 | **Weekly Review** | 3 Fragen: „Was war gut?", „Was war schwer?", „Was nimmst du mit?" |
| 6 | **Voice Input** | Check-in per Spracheingabe (Web Speech API). |
| 7 | **Reminder** | Push-Benachrichtigung: „Hey [Name], dein Check-in wartet." Einmal täglich, abschaltbar. |
| 8 | **Einfache Atemübung** | Box Breathing: 4 Sek ein, 4 halten, 4 aus, 4 halten. Textbasiert, später Audio. |

---

## 3. P2-Features (Nach Launch)

- Personalisierte Insights aus Check-in-Daten
- KI-generierte Tageszusammenfassung
- Ernährungstracker (Zucker-Check)
- Beziehungs-Check-ins
- Community-Feature (anonyme Gruppen)

## 4. P3-Features (Später)

- happili Business (B2B)
- Hormon-Tracking
- Audio-Coachings
- Integration mit Kalender/Health-Apps

---

## 5. Screens & User Journey

| Screen | Funktion |
|--------|----------|
| 1. Landing Page | Waitlist + Coming-Soon-Badge |
| 2. Registrierung | 5 Frage-Blöcke, Begleiter benennen |
| 3. Dashboard | Check-in (1–10), To-dos, Verlauf |
| 4. Check-in | Skala 1–10 + optionaler Satz → „Danke, [Name]" |
| 5. Verlauf | 7/30 Tage als Linie |
| 6. Weekly Review | 3 Fragen mit Textfeldern |
| 7. Profil & Einstellungen | Reminder an/aus, Begleiter-Name ändern |

---

## 6. Tech Stack

| Layer | Technologie |
|-------|------------|
| Backend | Python / Flask |
| Datenbank | SQLite (MVP), später PostgreSQL |
| Frontend | HTML, CSS, JavaScript |
| Voice | Web Speech API |
| Deployment | Render |
| Hosting | render.com |

---

## 7. Erfolgsmetriken (MVP)

- 50 Registrierungen im ersten Monat
- 40% 7-Tage-Retention
- 25% 30-Tage-Retention
- ≥ 3,5/5 Zufriedenheit (In-App-Feedback)
