# happili – MVP-Spezifikation (Final, 04.06.2026)
## Integrierte Version: Anna AK + Businessplan V5 Kap. 10.2

---

## 1. MVP-Ziel

„Ein funktionierender täglicher Begleiter, auf individuelle Bedürfnisse zugeschnitten, mit diversen Anwendungen um deinen Alltag zu strukturieren und deine happiness zu steigern – den 50 Tester über 30 Tage nutzen."

---

## 2. P1-Features (Must-Have für MVP)

### 🌟 H – HAPPINESS-SKALA & REVIEWS (MVP-KERN)

| # | Feature | Beschreibung |
|---|---------|-------------|
| H1 | Täglicher Check-in & Check-out + Journaling | Morgens: Skala 1–10 + 3 Fragen. Abends: Skala 1–10 + 6 Fragen. Journaling untertags mit KI-Ableitung. |
| H2 | Entscheidungs-Coach: Skala-Prognose | „Wo wärst du in X Monaten bei Option A vs. B?" – speichern, später zurückfragen. |
| H3 | Happiness-Verlauf (7/30/90/365 Tage) | Liniendiagramm, einfach visuell. |
| H4 | Weekly / Monthly / Quarterly / Yearly Reviews | Highlights, Lowlights, Learnings, Ziele – aus Results abgeleitet. |
| H5 | Personalisierte KI-Insights + Zusammenfassungen | Muster, Tages-/Wochen-/Quartals-/Jahres-Zusammenfassungen. |

### 🧠 A – MIND & EMOTION

| # | Feature | Beschreibung |
|---|---------|-------------|
| A1 | Stress-Soforthilfe (60-Sek-Interventionen) | Wenn Skala ≤ 4: Atemübung, Gedanken-Stopp. |
| A2 | Geführte Atemübungen | Box Breathing, 4-7-8. Mit Skala-Feedback. |
| A3 | Emotionales Barometer (Timeline) | Visuelle Timeline: Wann gings mir gut/nicht gut? |
| A4 | Glaubenssatz-Detektor | KI erkennt wiederkehrende Glaubenssätze → Awareness + Impulse. |

### 📋 D – ORGANIZE & STRUKTUR (MVP-KERN)

| # | Feature | Beschreibung |
|---|---------|-------------|
| D1 | AI-Tagesplaner mit Auto-Scheduling | Aus Check-in + Zielen: Tagesplan-Vorschlag. |
| D2 | „Was ist jetzt am wichtigsten?"-Assistent | happili analysiert Tasks + Skala + Energie → nächster Task. |
| D3 | Intelligente To-do-Priorisierung | Sortiert nach Skala-Effekt, Ziel-Relevanz, Energie. |
| D4 | Wochenplan-Generator | Aus Weekly Review + Zielen + Tasks: Wochenplan. |
| D5 | Time-Blocking-Ansicht | Visuelle Tages-/Wochenansicht, farbkodiert nach Energie. |
| D6 | Ziel-basierte Aufgabenstrukturierung | Tasks mit Review-Zielen verknüpfbar. |
| D7 | Sanftes Replanning | Kein „Du hast versagt" – „Wohin schieben wir's?" |
| D8 | Kalender-Integration | Google, Apple, Outlook einbinden. |

### ⚡ E – ROUTINES

| # | Feature | Beschreibung |
|---|---------|-------------|
| E1 | Morgenroutine-Builder | 3–5 Schritte definieren, tracken, Skala-Korrelation. |
| E2 | Abend-Wind-Down | Reflektieren, abschalten, Check-out-Routine. |
| E3 | Micro-Coaching-Nudges | Impulse über den Tag basierend auf Skala + Uhrzeit. |
| E4 | Habit-Streaks (positiv) | „5 Tage in Folge Check-in – stark!" Keine Bestrafung. |
| E5 | Sonntags-Reflexion & Wochenvorbereitung | Weekly Review + Wochenvorschau mit Zielen. |

### 🔔 N – PUSH & REMINDER

| # | Feature | Beschreibung |
|---|---------|-------------|
| N1 | Priorisierte To-do-Reminder | Morgens: Check-in + Top-3-Prios. Abends: Check-out. |

### 🎤 VOICE INPUT

| # | Feature | Beschreibung |
|---|---------|-------------|
| V1 | Voice Check-in & Check-out | Web Speech API. |
| V2 | Voice Journaling | „Was geht dir durch den Kopf?" per Sprache. |

---

## 3. Screens & User Journey

| Screen | Funktion |
|--------|----------|
| 1. Landing Page | Waitlist + Coming-Soon (Januar 2027) |
| 2. Registrierung | 5–7 Frage-Blöcke, Begleiter benennen, Erst-Skala |
| 3. Dashboard | Check-in, Top-3-To-dos, Mini-Verlauf, Reminder |
| 4. Check-in (Morgens) | Skala 1–10 + 3 Fragen → „Danke, [Name]" |
| 5. Check-out (Abends) | Skala 1–10 + 6 Fragen → „Danke, [Name]" |
| 6. Journaling | Skala + Freitext → KI-Ableitungen |
| 7. Entscheidungs-Coach | Option A vs. B + Zeithorizont |
| 8. Insights | Muster, Zusammenfassungen, Glaubenssatz-Hinweise |
| 9. Verlauf | 7/30/90/365 Tage Linie |
| 10. Reviews | Weekly/Monthly/Quarterly/Yearly mit Zielen |
| 11. Organize | Tagesplaner, Wochenplan, Priorisierung, Time-Blocking |
| 12. Routinen | Morgen/Abend, Nudges, Streaks |
| 13. Profil & Einstellungen | Reminder, Begleiter-Name, Kalender |

---

## 4. Tech Stack

| Layer | Technologie |
|-------|------------|
| Backend | Python / Flask |
| Datenbank | SQLite (MVP), später PostgreSQL |
| Frontend | HTML, CSS, JavaScript |
| Voice | Web Speech API |
| AI | Claude API / OpenAI API |
| Kalender | Google Calendar API, Apple CalDAV |
| Deployment | Render |

---

## 5. Erfolgsmetriken (MVP)

- 50 Registrierungen im ersten Monat
- 40% 7-Tage-Retention
- 25% 30-Tage-Retention
- ≥ 3,5/5 Zufriedenheit
- ≥ 60% nutzen Check-in/out an ≥ 5 Tagen/Woche
