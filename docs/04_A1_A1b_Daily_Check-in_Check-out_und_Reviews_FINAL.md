# 04_A1_A1b_Daily_Check-in_Check-out_und_Reviews

**Verbindliche happili-Regeln:** Nur happiness / happy. Immer happili-Skala. Sprecher ist immer happili (immer klein). Fragen und Impulse stehen direkt im Text. Kein Buddy. Kein „happili ist nicht X – sondern Y“. Keine P2-Inhalte. Keine negative Identitätssprache. Kein „müssen”. „Kein Druck“ statt „No Pressure“. Warm, direkt, einfach, intuitiv.
**Stand:** 27.08.2026 
**Source of Truth:** 260626 happili Businessplan v5 Juni 2026 Final 
**Wichtige Zusatzquellen:** happili_knowledge_Check-in-out-Feature.docx und happili_Buddy_Knowledge_Base_v2_AKU.docx 
**Status:** FINAL

## 1. Feature-Codes

- **A1 – Daily Check-in + Daily Review**
- **A1b – Weekly / Monthly / Quarterly / Yearly Reviews mit definierten Zielen**

MVP: **Ja**

## 2. Warum A1 und A1b in einem Dokument zusammengefasst sind

A1 und A1b sind funktional ein gemeinsames System:

- A1 liefert die täglichen Daten
- A1b verdichtet diese Daten über Zeit
- beide hängen direkt an H1
- beide bilden den emotionalen und reflektiven Nutzungsrhythmus von happili

**Wichtige Trennung:**

- **A1** = ausschließlich der tägliche Check-in (morgens) und Check-out (abends)
- **A1b** = die periodischen Reviews (Weekly / Monthly / Quarterly / Yearly) inkl. happili Sunday Review

## 3. Kurzbeschreibung

A1 und A1b bilden das tägliche und periodische Reflexionssystem von happili.

- **morgens (A1):** ein kurzer Check-in für Zustand, Bedarf und Fokus
- **abends (A1):** ein kurzer Check-out für Erkenntnisse, Energiedynamik und Tagesabschluss
- **wöchentlich, monatlich, quartalsweise, jährlich (A1b):** Rückblick, Muster, Ziele und Justierung

Die Grundidee ist: 
**kleine tägliche Einträge → klare Wochenbilder → tiefere Monats- und Quartalsreflexionen**

## 4. Erklärung für Nutzer:innen

### Kurzfassung für App oder Website

Mit deinen happili Check-in, Check-out und Reviews hilft dir happili, nicht einfach nur durch deinen Alltag zu rennen, sondern ihn bewusster zu erleben.

### Etwas ausführlicher

happili begleitet dich morgens und abends mit wenigen, klaren Fragen. 
So entsteht ein persönlicher Rhythmus:

- morgens spüren, wie es dir gerade geht
- tagsüber bewusster handeln
- abends verstehen, was dich happy gemacht oder belastet hat
- am Ende der Woche und über längere Zeiträume Muster erkennen

So wird aus einzelnen Tagen nach und nach ein verständlicheres Bild deines Lebens.

### Zentrale Wirkung

happili Check-ins und Check-outs helfen dir,

- dein Nervensystem ernster zu nehmen
- schneller zu merken, was du brauchst
- Erfolge und Energiequellen nicht zu übersehen
- wiederkehrende Belastungen früher zu erkennen
- deinen Alltag mit deinen Zielen zu verbinden

## 5. Produktprinzip

Die Architektur folgt dem Prinzip der **Progressive Summarization**:

- Daily Check-in und Daily Review erzeugen Tagesdaten
- diese werden im Weekly Review verdichtet
- Weekly Reviews fließen in Monthly Reviews
- Monthly Reviews fließen in Quarterly Reviews
- Quarterly Reviews fließen in den Yearly Review

So entsteht Tiefe, ohne dass die tägliche Nutzung schwer wird.

## 6. UX-Prinzipien für den MVP

1. **kurz und reibungsarm**
2. **mobil-first**
3. **kein Formulargefühl**
4. **happili-Skala immer zuerst**
5. **Tipp-Interface vor Komplexität**
6. **Spracheingabe über D11 optional andockbar**

### Konkret

- keine „Frage 1 / 2 / 3”-Beschriftung in der UI
- tippbare Kreise für die happili-Skala
- kurze Texte, klare Eingabefelder
- Spracheingabe als Komfortschicht, nicht als Zwang

## 7. A1 – Daily Check-in am Morgen

### Ziel

- Nervensystem-Check
- Selbstwahrnehmung
- Tagesfokus
- kleine Selbstfürsorge-Intention
- Grundlage für D1, D3 und N1

### Dauer

ca. **2 Minuten**

### Empfohlene MVP-Fragen

1. **Hey \[Name\]! Wie happy fühlst du dich gerade?** 
 Typ: happili-Skala 1–10

2. **Was geht heute Morgen in dir vor?** 
 Hinweis: emotional, mental, körperlich – alles, was gerade da ist

3. **Was brauchst du heute am meisten?**

 26. B. Ruhe, Fokus, Bewegung, ein Gespräch, Natur

4. **Worauf willst du heute deine Energie richten?** 
 Ziel: 1–3 Dinge, die heute wirklich wichtig sind

## 8. Output nach dem Daily Check-in

Nach dem Absenden bekommst du keinen trockenen „Gespeichert”-Hinweis, sondern eine klare, warme Rückmeldung von deinem happili.

### Der Output enthält

1. **einen passenden Satz zur happili-Skala**
2. **eine kurze Spiegelung des Check-in-Zustands**
3. **die Top-Prioritäten des Tages**
4. **optional einen gespiegelten Gedanken, wenn du selbst etwas klar benannt hast**
5. **einen Abschluss-Satz**

### Wichtige Produktgrenze

Eine **vollautomatische Glaubenssatz-Erkennung** ist P2. 
Im MVP gilt deshalb:

- happili darf nur spiegeln, was sprachlich klar im Input steckt
- keine tiefen psychologischen Zuschreibungen
- keine künstliche Diagnose

### Abschluss-Regel

Bei einer Bewertung von **4–10** endet der Check-in mit:

**Kein Druck 🙃**

Bei **3** kein „Kein Druck 🙃“, sondern Support-Hinweis. 
Bei **1–2** nur Krisenhilfe.

## 9. Check-in-Response-Logik nach Skalenbereich

### 10

„Wow – eine 10. Das ist etwas Besonderes. Genieß den Moment. Nimm dieses Gefühl mit in den Tag. Kein Druck 🙃”

### 9

„Eine 9 – das ist richtig stark. Nutze dieses Gefühl heute für dich. Ich freue mich sehr für dich. Kein Druck 🙃”

### 8

„Solide 8 – läuft. Kein Druck 🙃”

### 7

„Eine 7 – das ist ein guter Start. Kein Druck 🙃”

### 6

„Eine 6 – ich helfe dir, deine happiness heute zu stabilisieren. Du hast es in der Hand und ich helfe dir dabei. Kein Druck 🙃”

### 5

„Eine 5 – das klingt nach einem durchwachsenen Start. Lass uns eine kleine Sache finden, die dir heute hilft. Kein Druck 🙃”

### 4

„Eine 4 – das ist gerade nicht leicht für dich. Du hast es in der Hand und ich helfe dir dabei. Fangen wir klein an. Kein Druck 🙃”

### 3

„Du bist gerade bei 3 – das ist ein Zeichen, dass du viel trägst. Pass gut auf dich auf. Es kommen wieder bessere Tage. Wenn du magst, hol dir heute Unterstützung. Die Telefonseelsorge ist da: 0800 111 0 111 oder 0800 111 0 222.”

### 1–2

Nur Krisenhilfe, keine Coaching-Fragen.

Beispiel:

„Bitte hol dir jetzt Unterstützung. Telefonseelsorge: 0800 111 0 111 oder 0800 111 0 222. In akuten Notfällen: 112.”

## 10. A1 – Daily Check-out am Abend

### Ziel

- Tagesabschluss
- Energiedynamik erkennen
- Dankbarkeit und Erfolg nicht übersehen
- Belastungen sichtbar machen
- Learnings sichern
- Brücke zu A1b schlagen

### Dauer

ca. **3 Minuten**

### Empfohlene MVP-Fragen

1. **\[Name\], wie war dein Tag? Was ist dein happili-Level heute Abend?**

2. **Was hat dich heute beschäftigt?** 
 Gedanken, Situationen, Menschen, Gefühle

3. **Heutiges Erfolgserlebnis:** Was hast du heute erledigt? Auf was bist du stolz? Oder was hast du gelernt? Auch kleine Dinge zählen.

4. **Was hat dir heute Energie gegeben?** 
 Für welche 3 Dinge bist du heute dankbar?

5. **Was hat dir heute Energie gezogen?** 
 Was war anstrengend, was hat dich runtergezogen oder genervt?

6. **Welcher Gedanke hat dich heute am meisten begleitet?** 
 Beispiel: „Ich muss funktionieren” oder „Ich bin genug”

### Wichtiger Hinweis

Diese sechste Frage ist im MVP möglich, weil du selbst antwortest. 
Was **nicht** Teil des MVP ist: eine große automatische P2-Detektion von Glaubenssätzen.

## 11. Output nach dem Daily Check-out

Nach jedem Check-out zieht happili ein kurzes, klares Fazit.

### Diese Übersicht gehört in den MVP-Output

1. **happili-Level morgens vs. abends**
2. **kurze Summary des Check-out-Inputs**
3. **erledigte To-dos / Fortschritt**
4. **der Gedanke, der dich heute am meisten begleitet hat** (von dir selbst benannt)
5. **ein Motivationssatz**
6. **Abschluss:** „Gute Nacht, schlaf gut, \[Name\].”

## 12. Check-out-Response-Logik nach Skalenbereich

### 10

„Ein Tag mit 10 – das ist etwas Besonderes. Genieß diesen Moment. Und es ist auch okay, wenn morgen keine 10 da ist. Gute Nacht, schlaf gut, \[Name\].”

### 9

„Ein starker Tag. Nimm das Gefühl mit. Gute Nacht, schlaf gut, \[Name\].”

### 8

„Runde Sache. Gute Nacht, schlaf gut, \[Name\].”

### 7

„Ein stabiler Tag. Das zählt. Gute Nacht, schlaf gut, \[Name\].”

### 6

„Eine 6 heute. Du hast es in der Hand und ich helfe dir dabei. Morgen ist ein neuer Tag. Gute Nacht, schlaf gut, \[Name\].”

### 5

„Ein durchwachsener Tag mit 5. Ich bin für dich da. Lass uns morgen neu starten. Gute Nacht, schlaf gut, \[Name\].”

### 4

„Ein schwieriger Tag mit 4. Du hast ihn geschafft – das zählt. Morgen kann anders werden. Ich bin für dich da. Gute Nacht, schlaf gut, \[Name\].”

### 3

„Heute war hart. Du hast es durchgestanden. Wenn du reden willst: Telefonseelsorge 0800 111 0 111. Bitte pass gut auf dich auf.”

### 1–2

Nur Krisenhilfe, keine Coaching-Fragen.

## 13. A1b – Weekly Review

### Wann

Am Sonntag (oder dem vom Nutzer gewählten Wochenend-Tag).

### Ziel

- Wochenmuster erkennen
- Erfolge sichtbar machen
- Fokus für nächste Woche klären
- Verbindung zu D4, D6 und E5 schaffen

### Mindestinhalte

- Entwicklung der happili-Skala über die Woche
- stärkste Energiegeber
- stärkste Energieräuber
- wichtigste Erkenntnisse
- offene Schleifen / relevante Spannungen
- Fokus für nächste Woche
- **Nutzung von happili SOS (A2): wie oft, wann und mit welchem Auslöser**

### Automatische Weekly Summary

Nach dem Weekly Review generiert happili automatisch eine Wochen-Zusammenfassung. 
Zusätzlich ist sie jederzeit im „Woche”-Bereich abrufbar.

### happili free Nutzer:innen erhalten

- Weekly Summary
- Fazit für die Woche
- Prioritäten für die nächste Woche
- Motivationssatz

### SOS-Nutzung in den Reviews (verbindlich für Weekly, Monthly, Quarterly, Yearly)

Die Nutzung von happili SOS (A2) ist fester Bestandteil jeder Review-Auswertung.

**1. Häufigkeit**

- Wie oft wurde der SOS-Button im Zeitraum betätigt?
- An welchen Tagen und zu welchen Uhrzeiten?

**2. Auslöser**

- Was wurde eingesprochen oder gewählt? (Schlüsselwörter aus den Voice-Eingaben und den gewählten Soforthilfe-Optionen)
- Wie war die happili-Skala direkt davor und direkt danach?

**3. Entwicklung**

- Zunahme oder Abnahme der Nutzung im Vergleich zum Vorzeitraum
- War die Nutzung ein Ausreißer oder Teil eines Trends?

**4. Muster**

- Wiederholen sich gleiche Auslöser (z. B. Sonntagsabend, nach Meetings, vor einem Ziel aus D6)?
- Korreliert die Nutzung mit Energieräubern aus dem Check-out?

**Darstellung im Review**

- Weekly: Zahl der SOS-Momente plus ein Satz zur Einordnung.
- Monthly: Trend über den Monat mit den häufigsten Auslösern.
- Quarterly: Entwicklung über drei Monate – wird Selbstregulation eigenständiger?
- Yearly: Einordnung ins Gesamtbild, Wendepunkte benennen.

**Ton**

Weniger SOS-Nutzung ist kein Ziel, das erreicht werden muss. Mehr Nutzung ist kein Fehler. happili beschreibt die Entwicklung neutral und ohne Bewertung – als Information, nicht als Note.

## 14. A1b – Monthly Review

### Ziel

- Trends erkennen
- Ziele nachschärfen
- Anpassungen vornehmen

### Mindestinhalte

- Monatsverlauf der happili-Skala
- häufige Energiequellen und Energieräuber
- was hat stabilisiert?
- was hat aus dem Gleichgewicht gebracht?
- größte Erkenntnis des Monats
- **Entwicklung der SOS-Nutzung im Monat: Häufigkeit, häufigste Auslöser, Trend**
- Fokus für den nächsten Monat

## 15. A1b – Quarterly Review

### Ziel

- größere Lebensbewegungen sichtbar machen
- Zielabgleich
- strategische Justierung

### Mindestinhalte

- Entwicklung der happili-Skala über 3 Monate
- wiederkehrende Muster
- was hat wirklich etwas verändert?
- welche Ziele waren stimmig, welche nicht?
- **Entwicklung der SOS-Nutzung über drei Monate: wird Selbstregulation eigenständiger?**
- worauf liegt der Fokus im nächsten Quartal?

## 16. A1b – Yearly Review

### Ziel

- Jahresrückblick
- Visionsabgleich
- persönliches Lernen sichern

### Mindestinhalte

- durchschnittliche Entwicklung des Jahres
- wichtigste Wendepunkte
- stärkste regulatorische Hebel
- größte Entlastungen und Belastungen
- **SOS-Momente im Jahresverlauf: wo lagen die Wendepunkte?**
- was soll ins nächste Jahr mitgenommen werden?

## 17. Verknüpfung von Reviews mit Zielen

Laut Businessplan sind alle Reviews mit Zielen verknüpft. 
Für den MVP bedeutet das pragmatisch:

- Weekly Review = Wochenfokus
- Monthly Review = Monatsanpassung
- Quarterly Review = strategischer Zielabgleich
- Yearly Review = große Richtung / Visionsbezug

Diese Ziele speisen insbesondere:

- **D4 happili Wochenplan-Generator**
- **D6 happili Ziel-Kompass**
- **E5 happili Sunday Review**

## 18. Dateninput

A1 / A1b sammeln im MVP:

- Morgenwert der happili-Skala
- Abendwert der happili-Skala
- kurze Texte zu Zustand, Bedarf, Fokus, Energie, Belastung, Erkenntnis
- Wochenziele (A1b)
- Review-Inhalte über Woche / Monat / Quartal / Jahr
- optional Spracheingabe über D11
- **Nutzungsdaten aus A2 (happili SOS): Zeitpunkt, gewählte Option, eingesprochener Text**

## 19. Datenoutput

A1 / A1b liefern an andere Features:

- Tagesfokus für D1 und D3
- Reminder-Anlässe für N1
- Routinen-Anknüpfung für E1, E2, E5
- Zielableitungen für D4 und D6
- Verlaufsmaterial für H3
- **SOS-Auswertung für alle Reviews (A1b): Häufigkeit, Auslöser, Trend, Muster**

## 20. happili free / happili unlimited

### Verbindliche Produktlogik

- **happili free:** 1 Daily Check-in + 1 Daily Check-out täglich + Weekly Summary + Fazit für die Woche mit Prioritäten für nächste Woche + Motivation
- **happili unlimited:** volle A1/A1b-Architektur mit Daily, Weekly, Monthly, Quarterly, Yearly in voller Tiefe

### Upselling

happili free Nutzer:innen sehen ausgegraut: „Mit happili unlimited: Monthly, Quarterly und Yearly Reviews – erkenne die großen Zusammenhänge in deinem Leben.”

## 21. Abhängigkeiten zu anderen Features

### Benötigt

- **H1** happili-Skala
- optional **D11** für Spracheingabe

### Liefert an

- **A2** happili SOS (Trigger aus niedriger Skala)
- **A3** happili Breath
- **A4** happili Journaling
- **D1** happili Planner
- **D3** happili To-do-Ranking
- **D4 / D6** Planung aus Zielen
- **E1 / E2 / E5** Routinen und Wochenvorbereitung
- **N1** priorisierte Reminder
- **H3** happili Kurve

### Besonders eng gekoppelt

- A1 ↔ H1
- A1 ↔ D1
- A1b ↔ D4 / D6 / E5

## 22. Nicht enthalten / bewusst ausgeschlossen

Nicht Teil dieses Dokuments:

- P2-Mustererkennung als eigenes Feature
- P2-Glaubenssatz-Detektor als vollautomatische Engine
- Therapie- oder Diagnostiklogik
- Beziehungs- oder Ernährungsmodule
- A5 Emotionales Barometer (→ durch H3 abgedeckt)
- Sonntags-Extra innerhalb A1 (→ gehört zu A1b)

## 23. Entscheidende Kernaussage

> A1 und A1b machen aus einzelnen Tagen ein lesbares Bild deines Lebens – nicht durch mehr Aufwand, sondern durch einen klaren, täglichen Rhythmus und intelligente Verdichtung über Zeit.
