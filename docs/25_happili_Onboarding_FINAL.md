**Verbindliche happili-Regeln:** Nur happiness / happy. Immer happili-Skala. Sprecher ist immer happili (immer klein). Fragen und Impulse stehen direkt im Text. Kein Buddy. Kein „happili ist nicht X – sondern Y“. Keine P2-Inhalte. Keine negative Identitätssprache. Kein „müssen”. „Kein Druck“ statt „No Pressure“. Warm, direkt, einfach, intuitiv.
**Stand:** 27.08.2026 | **Source of Truth:** 260626 happili Businessplan v5 Juni 2026 Final | **Status:** FINAL

# 25_happili_Onboarding

## 1. Feature-Code

**25 | happili Onboarding** MVP: **Ja** | Tier: **happili free + happili unlimited**

## 2. Kurzbeschreibung

Das Onboarding ist der erste Berührungspunkt zwischen Nutzer:in und happili. In 7 Blöcken lernt happili die Nutzer:innen kennen – von den Basics bis zu den tiefen Werten. Das Onboarding differenziert transparent zwischen happili free und happili unlimited.

## 3. Warum die Anmeldefragen für happili so wichtig sind

Eine KI ohne Kontext ist nur ein Chatbot. Die Anmeldefragen liefern den essenziellen Kontext (Werte, Muster, Ziele), der happili von Tag 1 an zu einem *persönlichen* Begleiter macht.

## 4. Erklärung für Nutzer:innen

### Kurzfassung für App oder Tooltip

Willkommen bei happili! Wir stellen dir ein paar Fragen, damit happili dich wirklich kennenlernt und dich optimal unterstützen kann. Kein Druck – du kannst jederzeit pausieren.

### Etwas ausführlicher für Website oder Social Content

Das Onboarding ist der wichtigste Moment in deiner happili-Reise. Hier entsteht die Basis für alles, was happili später für dich tun kann. In etwa 10–15 Minuten führst du uns durch dein Leben – wie bei einem Gespräch mit einem guten Freund.

### Langfassung für spätere Website-Erklärung

Du beginnst mit den Basics. Dann wird es tiefer: Wo stehst du gerade auf deiner happili-Skala? Was beschäftigt dich? Welche Muster kennst du von dir? Was hast du schon probiert? Und schließlich: Was willst du wirklich? Fragen die grau hinterlegt sind, sind exklusiv für happili unlimited – du kannst sie erst nach einem Upgrade ausfüllen. So siehst du von Anfang an, was happili unlimited dir zusätzlich bietet. Deine Daten werden ausschließlich für happili genutzt – kein Verkauf, kein Tracking.

## 5. Ziel und Nutzen

- Deinen happili mit allen relevanten Informationen ausstatten.
- Personalisierung vom ersten Moment.
- Psychologisch fundierte Fragen, um dich maximal zu supporten.
- Kann jederzeit pausiert werden.

## 6. Kern-Logik im MVP

**Kennzeichnung im Onboarding**

| Zeichen / Darstellung | Bedeutung |
| --- | --- |
| `*` am Ende der Frage | Pflichtfeld. Ohne Antwort ist die Anmeldung nicht abschließbar. |
| kein Zeichen | Empfohlen, aber leer lassbar. |
| grau hinterlegt + Label „unlimited“ | Frage aus happili unlimited. Erst nach dem Upgrade ausfüllbar. |

- **Block 1 (Basics)\*:** Name, E-Mail, Passwort.
- **Block 2 (Status Quo):** happili-Skala, aktuelle Überforderung.
- **Block 3 (Muster):** Bekannte Selbstsabotage-Muster.
- **Block 4 (Historie):** Was wurde schon probiert?
- **Block 5 (Ziele):** Was soll in 6 Monaten anders sein?
- **Block 6 (Werte - unlimited):** Top 5 Werte.
- **Block 7 (Alltag - unlimited):** Tagesablauf, innere Sätze.

## 7. Spezifische Elemente / Details

- Fortschrittsbalken oben.
- “Später ausfüllen” Button für alle nicht-essenziellen Fragen.
- Pflichtfragen sind mit `*` gekennzeichnet. Ohne Ausfüllen ist die Anmeldung nicht abschließbar – der Button bleibt blockiert.
- Empfohlene Fragen tragen kein Zeichen und dürfen leer gelassen werden.
- Fragen aus happili unlimited werden grau hinterlegt und zusätzlich mit dem Label „unlimited“ gekennzeichnet.

## 8. Wo die Anmeldefragen im MVP eingesetzt werden

- Direkt nach dem Download / der Registrierung.
- Später im Profil-Bereich editierbar.

## 9. UX-Empfehlung für den MVP

- Eine Frage pro Screen (Typeform-Style), um Überforderung zu vermeiden.
- Warme, einladende UI. Keine Formular-Optik.

## 10. Response-Logik von happili

- happili kommentiert die Eingaben sanft: “Danke für deine Ehrlichkeit. Das hilft mir sehr, dich zu verstehen.”

## 11. Personalisierungsregeln

- Die Antworten aus diesem Flow bilden die Grund-DNA für alle zukünftigen Personalisierungen in der App.

## 12. Dateninput

- Text, Single-Choice, Multi-Choice, Skalen.

## 13. Datenoutput

- User-Profil-Datenbank.
- Initialer Kontext für den LLM-Prompt von happili.

## 14. Free / happili unlimited

- **happili free:** Blöcke 1–5. Blöcke 6–7 sichtbar, aber ausgegraut.
- **happili unlimited:** Alle 7 Blöcke.
- Upselling-Prinzip: Kein aggressives Marketing – die ausgegrauten Blöcke zeigen von selbst, was mit unlimited möglich ist.

## 15. Abhängigkeiten zu anderen Features

| Benötigt | Liefert an |
|-----------------------|------------------------------------------------------------------------------------|
| — (Erster Touchpoint) | H1 (Baseline), A1 (Ansprache), D1 (Tagesablauf), H2 (Werte), happili-Mustererkennung |

## 16. Nicht enthalten / bewusst ausgeschlossen

- Keine psychologischen Testverfahren oder Diagnostik.
- Keine Pflichtfragen, die zu tief gehen.
- Keine Fragen zu Finanzen, Spiritualität oder traumatischen Erlebnissen.

## 17. Entscheidende Kernaussage

> Das Onboarding ist der erste Dialog mit deinem happili. Die Grundlage für einen Weg zu mehr Regulation und happiness.
