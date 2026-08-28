**Verbindliche happili-Regeln:** Nur happiness / happy. Immer happili-Skala. Sprecher ist immer happili (immer klein). Fragen und Impulse stehen direkt im Text. Kein Buddy. Kein „happili ist nicht X – sondern Y“. Keine P2-Inhalte. Keine negative Identitätssprache. Kein „müssen”. „Kein Druck“ statt „No Pressure“. Warm, direkt, einfach, intuitiv.
**Stand:** 27.08.2026 | **Source of Truth:** 260626 happili Businessplan v5 Juni 2026 Final | **Status:** FINAL

# 19_D11_happili_Voice

## 1. Feature-Code

**D11 – happili Voice** MVP: **Ja** | Tier: **happili free begrenzt / happili unlimited erweitert**

## 2. Kurzbeschreibung

happili Voice ist deine Spracheingabe in happili. Sprich deine Gedanken, To-dos, Check-ins oder Journal-Einträge einfach ein – happili verarbeitet sie und sortiert sie in die richtigen Features ein. Perfekt für unterwegs oder wenn Tippen zu viel ist.

## 3. Warum D11 für happili so wichtig ist

Tippen erfordert kognitive Kapazität und freie Hände. Eine Spracheingabe senkt die Hürde zur Nutzung drastisch, besonders in Momenten der Überforderung oder wenn man unterwegs ist. Es macht alles einfacher.

## 4. Erklärung für Nutzer:innen

### Kurzfassung für App oder Tooltip

Sprich einfach drauf los – happili hört zu und bringt deine Worte an die richtige Stelle: Check-in, To-dos, Journal. Wie ein Diktiergerät, nur schlauer.

### Etwas ausführlicher für Website oder Social Content

Tippen ist nicht immer die beste Art, seine Gedanken festzuhalten. Besonders nicht, wenn du gestresst bist. Oder unterwegs. Oder einfach keine Lust auf Tippen hast. happili Voice ist die Lösung: Du sprichst deine Gedanken ein, und happili verarbeitet sie.

### Langfassung für spätere Website-Erklärung

Sagst du „Ich fühle mich heute bei 6, bin eigentlich gut drauf, aber die Präsentation stresst mich“, dann landet die 6 im Check-in, das Gefühl im Check-in-Textfeld und die Präsentation als To-do mit hoher Priorität. Sagst du „Ich bin gerade total überfordert“, öffnet happili direkt die happili SOS (A2). D11 ist ein reiner Input-Layer – es speichert nichts eigenständig, sondern verteilt deine Worte an die richtigen Features. Im MVP nutzen wir die Web Speech API – das funktioniert direkt im Browser, schnell und ohne externe Kosten.

## 5. Ziel und Nutzen

- Zugang zu happili auch bei wenig Zeit, unterwegs oder wenn Tippen zu viel ist.
- Natürliche Eingabe – so einfach wie Sprechen.
- Besonders wertvoll für Nutzer:innen 60+ oder mit motorischen Einschränkungen.
- Senkt die Hürde für tägliche Nutzung drastisch.
- In Stress-Momenten schneller als Tippen – direkt zur SOS-Hilfe.

## 6. Kern-Logik im MVP

- Spracheingabe für: Check-in/out (A1), „SOS“-Tool (A2), Journal (A4), To-dos (D3), Tagesplanung (D1).
- Verarbeitung: happili erkennt, ob du eine Aufgabe, ein Gefühl oder eine Reflexion einspricht, und sortiert den Text entsprechend ein.
- Nutzung der Web Speech API für direkte Browser-Verarbeitung.
- Funktioniert standalone (Mikrofon-Button) und innerhalb anderer Features.

## 7. Spezifische Elemente / Details

- Zentraler Mikrofon-Button (z.B. in der Tab-Bar).
- Visuelles Feedback (Wellenform), dass zugehört wird.

## 8. Wo D11 im MVP eingesetzt wird

- Überall dort, wo Texteingabe möglich ist (Check-in, Journal, To-dos).
- Als globaler “Quick Add” Button.

## 9. UX-Empfehlung für den MVP

- Der Mikrofon-Button muss groß und leicht erreichbar sein.
- Transkription sollte in Echtzeit (oder nah dran) auf dem Bildschirm erscheinen, damit die Nutzer:in sieht, dass sie verstanden wird.

## 10. Response-Logik von happili

- “Verstanden. Ich habe die Präsentation auf deine To-do-Liste gesetzt und deinen Check-in gespeichert.”

## 11. Personalisierungsregeln

- happili lernt spezifische Begriffe oder Namen, die die Nutzer:in oft verwendet.

## 12. Dateninput

- Audio-Stream (wird lokal via Web Speech API in Text umgewandelt).

## 13. Datenoutput

- Text-Strings, die an die jeweiligen Features (A1, A4, D3) weitergegeben werden.

## 14. Free / happili unlimited

- **happili free:** 2× täglich Spracheingabe (Check-in + Check-out).
- **happili unlimited:** Unbegrenzte Spracheingabe in allen Features.
- Upselling-Hinweis: „Mit happili unlimited: Sprich deine To-dos, Gedanken und Pläne einfach ein – wann und wo du willst.“

## 15. Abhängigkeiten zu anderen Features

| Benötigt | Liefert an |
|--------------|-----------------------------------------------------------------|
| (Standalone) | A1 (Check-in), A2 (SOS), A4 (Journal), D1 (Planer), D3 (To-dos) |

D11 ist ein reiner Input-Layer – es liefert Text an andere Features, speichert aber nichts eigenständig. Keine Audioaufnahmen werden gespeichert.

## 16. Nicht enthalten / bewusst ausgeschlossen

- Kein voller Voice-Assistant (keine Alexa/Siri-Funktionalität).
- Keine gespeicherten Audioaufnahmen (nur der erkannte Text wird gespeichert).
- Keine Offline-Spracherkennung.
- Kein Telefonie-Feature.

## 17. Entscheidende Kernaussage

> happili Voice macht happili ganz einfach zugänglich – für alle, die lieber sprechen als tippen.
