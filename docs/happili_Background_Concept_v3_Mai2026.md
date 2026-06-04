# happili – Die Happiness-Plattform
## Hintergrund & Konzept | Anna Kurmulis | Mai 2026

> **happili in einem Satz:**
> *„happili ist dein AI-Coach für ein Leben nach deiner eigenen Happiness-Skala."*

---

## 1. Die Vision

happili ist eine KI-gestützte Plattform, die Menschen im stressigen Alltag hilft, mehr Struktur, Fokus und Leichtigkeit zu finden. Life Coach + Personal Assistant in einem. Reguliert durch individuelle KI-Analysen – mit der **Happiness-Skala** als zentralem Kompass.

**Die Kernidee:** Happiness ist kein Zufall. Happiness entsteht durch Selbstreflexion, Struktur und smarte Unterstützung im richtigen Moment. Messbar. Greifbar. Regulierbar.

> **Hinweis:** Dieses Dokument ist die kompakte Hintergrund-Erzählung zu happili. Der vollständige Businessplan mit allen Details (Features, Pricing, Timeline, Backlog, Finanzplanung, Wettbewerbsanalyse) liegt als **Businessplan v5 (Mai 2026)** vor. Dieses Dokument dient als schneller Einstieg, Pitch-Grundlage und Content-Quelle.

---

## 2. Das Problem

Die meisten Menschen kämpfen mit:

- **Überforderung:** Zu viele To-dos, zu wenig Fokus
- **Stress & Overwhelm:** Das Nervensystem ist dauerhaft überlastet
- **Mangelnder Struktur:** Kein System für den Alltag (trotz Trello & Co.)
- **Beziehungsfrust:** Kommunikationsmuster, die unglücklich machen
- **Fehlende Selbstreflexion:** Kein regelmäßiger Check-in mit sich selbst
- **Kein innerer Kompass:** „Welche Entscheidung ist richtig für mich?" – chronische Unklarheit
- **Therapie-Hemmschwelle:** Viele Menschen (besonders 60+, Männer 40+) gehen nicht zum Therapeuten – aus Scham, Überforderung oder weil kein Platz frei ist. Stattdessen nutzen immer mehr ChatGPT als anonymen Therapeuten-Ersatz.

Bestehende Lösungen (Meditations-Apps, To-do-Listen, Coaching-Plattformen) adressieren immer nur einen Teil des Problems. **Was fehlt, ist eine ganzheitliche Lösung, die Struktur, Reflexion, AI-Unterstützung und persönliches Wachstum in einem Tool vereint – ohne Hemmschwelle.**

---

## 3. Die Lösung – Das Herzstück: Die Happiness-Skala

**Was ist die Happiness-Skala?**

Eine 1–10-Skala, auf der Nutzer:innen täglich ihre Happiness verorten – und jede wichtige Entscheidung mit der Skala koppeln. Entwickelt aus Annas eigener, über Jahre gelebter Praxis.

**Wie wird sie eingesetzt?**

| Anwendungsbereich | Beispiel |
|---|---|
| Tägliche Selbstwahrnehmung | „Wo stehst du heute auf deiner Happiness-Skala?" |
| Entscheidungs-Coach | „Job-Wechsel ja/nein – wo bin ich auf der Skala in 6 Monaten bei Ja? Bei Nein?" |
| Beziehungs-Check | „Wie steht meine Skala vor/nach Zeit mit Person X?" |
| Routine-Check | „Welche Routinen heben meine Skala? Welche ziehen runter?" |
| Ort & Umfeld | „München vs. Athen – wo bin ich höher auf der Skala?" |

---

## 4. Kernfunktionen (MVP – Launch Januar 2027)

### 🌟 Happiness-Skala & Reviews (H)
- **Tägliche Happiness-Skala (1–10)** mit Kontext-Tags
- **Entscheidungs-Coach:** Skala-Prognose für Lebensentscheidungen
- **Verlaufs-Visualisierung:** Daily / Weekly / Monthly / Quarterly / Yearly

### 🤖 Daily Check-in (Morgen)
- Happiness-Level (1–10)
- Energie-Level (1–10)
- Fokus für heute (Top 3 Prioritäten)
- Was könnte heute herausfordernd werden?
- Stimmungs-Barometer

### 🌙 Daily Review (Abend)
- Wie war mein Happiness-Level heute? (1–10)
- Peak-Moment des Tages
- Was hat mich runtergezogen?
- Was habe ich gelernt?
- Was nehme ich mir für morgen vor?

### 📊 Weekly / Monthly / Quarterly / Yearly Review
- Zusammenfassung der täglichen Check-ins & Reviews
- Muster-Erkennung: Was pusht mich? Was bremst mich?
- Ziel-Fortschritt mit definierten Zielen
- Langzeit-Trends: Happiness-Entwicklung
- Strategische Lebensplanung

### 🤖 AI-Features
- **Muster-Erkennung:** Welche Aktivitäten, Menschen, Umgebungen beeinflussen deine Happiness?
- **Stress-Intervention:** Atemübungen, Mini-Coachings im richtigen Moment
- **To-do-Priorisierung:** AI-gestützte Entscheidung – was ist WIRKLICH wichtig?
- **Voice Input (P2):** Check-ins per Spracheingabe – schnell, einfach, unterwegs (besonders wertvoll für Zielgruppe 60+)
- **Relationship Insights (P2):** Muster in Beziehungen erkennen

### ⚡ Routinen & Struktur
- Morgenroutine-Builder
- Abend-Wind-Down-Routine
- Micro-Coaching-Nudges („Trink Wasser", „Atme durch")
- AI-Tagesplaner mit Auto-Scheduling
- Intelligente To-do-Priorisierung
- Kalender-Integration (Google, Apple, Outlook)

---

## 5. Technische Basis

| Bereich | Tool |
|---|---|
| Backend | Python (Flask) |
| Frontend | HTML, CSS, JavaScript (Web Speech API für Voice Input) |
| KI-Integration | Claude API, OpenAI API, Perplexity |
| Deployment | Render (Start) → Hetzner EU (Skalierung) |
| Entwicklung | **CodingFleet + AI Agents (Eigenentwicklung)** |
| Datenschutz | DSGVO-konform, EU-Server, Datenhoheit beim Nutzer |

---

## 6. Geschäftsmodell

### B2C

| Tier | Preis | Enthalten |
|---|---|---|
| **happili FREE** | 0 € | Happiness-Skala (1x täglich), Daily Check-in, 1 Atemübung/Tag, Basis-Tagesplaner (3 Tasks), Mini-Journaling, Sonntags-Review, 1 Reminder |
| **happili PLUS** | **14,99 €/Monat** | Alle MVP-Features unbegrenzt: Skala, komplette Review-Architektur (Daily/Weekly/Monthly/Quarterly/Yearly), AI-Tagesplaner, Routinen, Priorisierung |
| **happili PRO** *(ab Q4 2027)* | **34,99 €/Monat** | Alles aus PLUS + 1 Live-Coaching-Session/Monat (50–60 Min) + Premium-Features |

### B2B – happili for Teams (ab Q3 2027)

- **Lizenzierung an Unternehmen** (19–29 €/MA/Monat)
- **Anonymisierte Team-Insights** für Führungskräfte: „Stress-Level im Team gestiegen" – nie Einzeldaten
- **Goldene Datenschutz-Regel:** Keine individuellen MA-Daten für Führungskräfte sichtbar. Nur aggregierte Werte ab 5 MA.
- **Wöchentliche Führungs-Summary** mit konkreten Impulsen
- Integration in bestehende HR- & Health-Systeme
- Buyer: HR-Leitung, Geschäftsführung, Team-Leads

---

## 7. USP – Was happili einzigartig macht

1. **Happiness-Datenanalyse:** Kein Bauchgefühl – echte Daten über das eigene Wohlbefinden. Muster werden sichtbar, Entscheidungen faktenbasiert.
2. **Happiness-Skala als Entscheidungs-Coach:** Kein Wettbewerber nutzt diese Mechanik
3. **Ganzheitlich:** Struktur + Reflexion + AI + (später) Coaching in EINEM Tool
4. **Keine Hemmschwelle:** Weder Therapie- noch KI-Hürde – niederschwelliger Einstieg für alle Altersgruppen
5. **Community-getrieben:** Features basieren auf echtem Nutzer-Feedback und Voting
6. **Anna's einzigartige Mischung:** 20 Jahre Brand Marketing + lebenslange Happiness-Forschung + Ernährungsberaterin-Ausbildung + KI-Kompetenz
7. **AI-first, Human-centered:** AI als Werkzeug, nicht als Ersatz für Menschlichkeit
8. **Gender-neutral:** Bewusst nicht als „Frauen-App" positioniert – warm, aber nicht feminin

---

## 8. Annas Story – Warum happili?

Anna Kurmulis, geboren 1982. Die älteste von drei Kindern. Ein cholerischer Vater. Eine überforderte Mutter. Früh gelernt: **Kontrollieren, funktionieren, alles im Griff haben.**

20 Jahre Brand Marketing. Agenturen wie Porsche, Avantgarde. Klienten wie McFIT, weg.de. Erfolgreich – und innerlich oft am Limit.

Irgendwann begann Anna, eine **mentale Happiness-Skala** zu führen. Welche Stadt? Welcher Mann? Welcher Job? Die Skala wurde ihr Kompass. Sie hat nie gelogen.

Parallel entdeckte sie die Macht der Ernährung: Zucker, Milchprodukte, Gluten – Auswirkungen auf die Skala. Sie machte eine **Ausbildung zur Ernährungsberaterin**, um zu verstehen, was in ihr passiert.

Heute, mit 44, baut sie happili: das Werkzeug, das sie mit 25, mit 30, mit 35 gebraucht hätte. Kein Guru-Ding. Sondern ehrliche, datenbasierte Self-Regulation – für jeden zugänglich.

> **happili hilft Menschen nicht dabei, jemand anderes zu werden.**
> **Sondern wieder mehr sie selbst zu sein.**

---

## 9. Der Name & die Marke

**happili** – eine Wortschöpfung aus „happy" und „happily". International verständlich, leicht, positiv.

**Das visuelle Markenzeichen:** Der Punkt auf dem zweiten „i" wird zum Smiley:
> happil**☺**

Dieser Smiley wird zum App-Icon, zum Favicon, zum Brand-Moment in allen Touchpoints. Er taucht als Belohnungs-Moment nach abgeschlossenem Check-in auf.

---

## 10. Zielgruppe

### Primär (B2C)
**Frauen 30–45 Jahre** im Kern – aber gender-neutral kommuniziert, sodass auch **Männer 30–50** sich angesprochen fühlen.

Drei Persona-Cluster:
- **„Die erschöpfte High-Performerin"** (30–40): Karriere, burnout-gefährdet
- **„Die Sandwich-Mama"** (35–45): Kinder + Eltern + Job
- **„Der überarbeitete Macher"** (35–50): Führung/Selbstständigkeit, „darf nicht schwach sein"

### Die unterschätzte Zielgruppe: Therapie- & KI-Hemmschwelle
Menschen **60+** und **Männer 40+**, die keine Therapie-Hemmschwelle überwinden würden – aber eine Skala von 1–10 führen. Kein Stigma. Kein „Krankheits"-Label. Keine Angst vor KI.

### Sekundär (B2B)
HR-Leitungen, Geschäftsführungen, Team-Leads – ab Q3 2027.

---

## 11. Roadmap 2026/2027

| Phase | Zeitraum | Meilenstein |
|---|---|---|
| **Konzeption** | Mai–Juni 2026 | Businessplan v5, Handles sichern, Building in Public starten |
| **Content & Brand** | Juni–Aug 2026 | Greece-Foto-Shooting, Marketing-Konzept, UI/UX |
| **MVP-Entwicklung** | Sep–Okt 2026 | CodingFleet + AI Agents |
| **Beta-Test** | **November 2026** | 20–50 Tester:innen |
| **Anpassungen** | **Dezember 2026** | Feedback einarbeiten |
| **Public Launch B2C** 🚀 | **Januar 2027** | happili FREE + PLUS |
| **100+ zahlende Nutzer:innen** | März–April 2027 | |
| **Live-Coaching-Pilot** | Q3 2027 | 1–2 Coaches |
| **happili PRO Launch** | Q4 2027 | Mit Live-Coaching |
| **happili for Teams Pilot** | Q3/Q4 2027 | 1–2 Unternehmen |
| **Break-even** | Ende 2027 / Anfang 2028 | |

---

## 12. Nächste Schritte (Diese Woche)

- [ ] Domain `happili.app` + `happili.de` registrieren
- [ ] Instagram `@happili.app` + TikTok `@happili.app` Handle sichern
- [ ] LinkedIn-Unternehmensseite „happili" anlegen
- [ ] **Erster LinkedIn-Post: „Die Happiness-Skala"** – Building in Public startet jetzt

---

> *Mehr Happiness im Alltag. Für uns alle.* ☺
>
> *happiness einfach regulieren.*

— Anna Kurmulis, Mai 2026
