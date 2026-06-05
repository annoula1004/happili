# happili – Daten-Verknüpfungs-Plan
## Wie alle Features & Eingaben zusammenhängen

---

## 1. Zentrales Datenmodell

```
                    ┌──────────────────────────┐
                    │     USER-PROFIL           │
                    └──────────┬───────────────┘
                               │
            ┌──────────────────┼──────────────────┐
            ▼                  ▼                  ▼
    ┌───────────────┐  ┌───────────────┐  ┌───────────────┐
    │ DAILY CHECK-  │  │   ROUTINES    │  │   ORGANIZE    │
    │ IN / OUT /    │  │   E1–E5       │  │   D1–D8       │
    │ JOURNAL       │  │               │  │               │
    └───────┬───────┘  └───────┬───────┘  └───────┬───────┘
            │                  │                  │
            └──────────────────┼──────────────────┘
                               │
                               ▼
                    ┌──────────────────────────┐
                    │   INSIGHTS-ENGINE (H5)   │
                    │   KI-gestützt             │
                    └──────────┬───────────────┘
                               │
            ┌──────────────────┼──────────────────┐
            ▼                  ▼                  ▼
    ┌───────────────┐  ┌───────────────┐  ┌───────────────┐
    │ TO-DO-        │  │ ROUTINEN-     │  │ REVIEW-       │
    │ ABLEITUNGEN   │  │ EMPFEHLUNGEN  │  │ ZUSAMMEN-     │
    │               │  │               │  │ FASSUNGEN     │
    └───────────────┘  └───────────────┘  └───────────────┘
```

---

## 2. Konkrete Datenflüsse

### 2.1 Check-in → To-do-Priorisierung

| Von | Verarbeitung | Nach |
|-----|-------------|------|
| H1: Skala-Wert (morgens) | Vergleich mit Baseline + Wochentags-Muster | D3: „Deine Skala ist heute 5 – Fokus auf Energiespender." |
| H1: „Was brauchst du heute?" | Stichwort-Erkennung | D1: Tagesplan filtert nach Energie-Level |
| H1: „Deine 3 Prios" | Abgleich mit Zielen aus H4 | D3: Prios nach Ziel-Relevanz sortiert |

### 2.2 Check-out → Review-Aggregation → Insights

| Von | Verarbeitung | Nach |
|-----|-------------|------|
| H1: Check-out-Skala | Delta zu Check-in | H3: Liniendiagramm |
| H1: „Energie-Geber/Räuber" | Kategorisierung | H5: Wochen-Muster |
| H1: „Glaubenssatz?" | Text-Analyse auf Wiederholungen | A4: Glaubenssatz-Detektor |
| H1: „Wofür dankbar?" | Sammlung | H5: Monats-Dankbarkeits-Wolke |

### 2.3 Routinen (E) ↔ Skala (H1)

| Von | Verarbeitung | Nach |
|-----|-------------|------|
| E1: Morgenroutine ausgeführt? | Korrelation mit Check-in-Skala | H5: „Mit Routine +1.2 Punkte höher" |
| E4: Habit-Streak | Positives Reinforcement | N1: Reminder-Text angepasst |
| E5: Sonntags-Review | Zieldefinition nächste Woche | D4: Wochenplan-Generator |

### 2.4 Entscheidungs-Coach (H2) → Rück-Check

| Von | Verarbeitung | Nach |
|-----|-------------|------|
| H2: Option A vs. B, Zeithorizont X | Speichert Prognose | Nach X Monaten: Push-Rückfrage |
| H2: Mehrere Entscheidungen | Vergleich mit tatsächlichem Verlauf | H5: „Deine Prognosen lagen 1.3 Punkte daneben" |

### 2.5 Alles → Insights-Engine (H5)

```
INPUTS: daily_log, routine_log, task_log, goals, decisions, gratitude_log, belief_patterns
   │
   ▼
INSIGHTS-ENGINE (Claude/OpenAI API, 1x täglich um 03:00 UTC)
   │
   ▼
OUTPUTS: Tages-Zusammenfassung, Wochen-Muster, To-do-Empfehlungen, Glaubenssatz-Impulse,
         Entscheidungs-Rückblick, Monats-Review
```

---

## 3. Datenbank-Schema (Minimalstruktur)

```sql
users (id, name, email, password_hash, companion_name, baseline_skala, created_at)

daily_logs (id, user_id, date, morning_skala, morning_q1, morning_q2, morning_q3,
  evening_skala, evening_q1..q6, journal_entry, journal_skala, created_at)

routines (id, user_id, date, morning_done, evening_done, nudges_followed, streak_days)

tasks (id, user_id, title, priority, energy_level, goal_id, due_date, completed, created_at)

goals (id, user_id, text, timeframe, source_review_type, progress, completed, created_at)

decisions (id, user_id, option_a, option_b, predicted_skala_a, predicted_skala_b,
  horizon_months, actual_skala_a, actual_skala_b, created_at, resolved_at)

gratitude_log (id, user_id, date, entry)

belief_patterns (id, user_id, phrase, category, first_detected, last_detected, frequency)

weekly_stats (user_id, week_start, avg_skala, skala_trend, top_energy_giver,
  top_energy_drainer, dominant_belief, completed_tasks_pct)

monthly_stats (user_id, month_start, avg_skala, skala_trend, goal_progress_pct,
  insights_summary_text)
```

---

## 4. Implementierungs-Reihenfolge (MVP)

| Sprint | Features | Warum? |
|--------|----------|--------|
| Sprint 1 | User-Auth, Onboarding, H1 (Check-in/out Basis) | Fundament |
| Sprint 2 | H3 (Verlauf), N1 (Reminder) | Erste Ableitung aus Sprint-1-Daten |
| Sprint 3 | D1, D2, D3 (To-do + Priorisierung) | Braucht Check-in-Daten aus Sprint 1 |
| Sprint 4 | H4 (Weekly Review), E5 (Sonntag) | Aggregiert Sprint-1/2/3-Daten |
| Sprint 5 | E1, E2, E4 (Routinen), A2 (Atmung) | Korrelation mit Skala |
| Sprint 6 | D4–D8 (voller Organize) | Baut auf Zielen + To-dos + Routinen |
| Sprint 7 | H5 (KI-Insights), A3, A4 | Braucht ALLE vorherigen Daten |
| Sprint 8 | H2 (Entscheidungs-Coach), V1, V2 (Voice) | Convenience & Edge-Cases |
| Sprint 9 | E3 (Nudges), H4-Erweiterungen | Feinschliff |

---

## 5. Qualitätssicherung der Verknüpfungen

| Testfall | Erwartetes Verhalten |
|----------|---------------------|
| User checkt mit Skala 4 ein | To-dos priorisiert nach „Energiespender" |
| User markiert Meeting als Energieräuber | Nächster Dienstag: Nudge vor Meeting |
| User definiert Ziel im Weekly Review | Neue To-dos mit Ziel-Markierung |
| User macht 3 Tage Morgenroutine | Insights: „Skala +1.2 mit Routine" |
| H2-Entscheidung gespeichert | Nach Ablauf: automatische Rückfrage |

### Technische Validierung

- `daily_log.user_id + date` = unique constraint
- User-Löschung → Kaskade aller verknüpften Daten
- Aggregierte Stats per Cron-Job vorberechnet (nicht live)
- KI-Insights (H5): max. 1x/Tag/User

---

## 6. Zusammenfassung

> Kein Feature steht allein. Jede Eingabe fließt in einen gemeinsamen Datenpool – jede Ausgabe (To-do, Insight, Nudge, Zusammenfassung) wird daraus gespeist.

Je mehr der Nutzer happili nutzt, desto persönlicher und treffsicherer wird es.
