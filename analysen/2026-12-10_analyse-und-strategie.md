# @ademxkartal – Analyse und Strategie bis zum Kampf am 06.02.2027

**Autor:** Social-Media-Berater (Bewerbungsarbeit) · **Erstellt:** 10.12.2026
**Datenstand:** Abruf vom **09.12.2026, 09:45 UTC** (`data/2026-12-09/`). Ein frischer Abruf am 10.12. ist
fehlgeschlagen, weil die Sitzung nicht in der Cloud-Umgebung „instagram" lief und der Netzwerk-Proxy
`graph.facebook.com` abgelehnt hat. Alle Zahlen hier sind echte Werte vom 09.12., nichts ist geschätzt.

---

## 0. Bekannte Lücken in den Daten

- **Beiträge vom 07.12. und 08.12.** waren zum Abruf jünger als 48 Stunden. Ihre Insights laufen nach und
  gelten hier als vorläufig.
- **Kommentartexte** liegen nicht vor (`comments.json` ist per `.gitignore` vom Repo ausgeschlossen). Bewertet
  wird nur die Anzahl der Kommentare.
- **Stories** liefert Meta nur als 30-Tage-Summen, nicht pro Story.
- **Reels** liefern über die API keine Profilbesuche und keine Follows pro Beitrag. Diese beiden Werte gibt
  es nur für Feed-Beiträge (Bild, Karussell).
- **Referenz nach Beitragstyp (letzte 90 Tage):** Reels n = 13 (brauchbar), Bilder n = 3 (dünn), Karussells
  n = 0 (keine Referenz möglich).
- **Zwischen dem 23.11. und dem 09.12. wurden 62 Beiträge entfernt oder archiviert** (51 Reels, 10 Bilder,
  1 Karussell), überwiegend die schwächeren. Die heutigen Mediane sind dadurch nach oben verzerrt; ich
  nenne an den betroffenen Stellen zusätzlich die Werte vom 23.11.
- Demografie: Meta liefert nur die Top-45-Städte; bei 32 % der Follower ist das Geschlecht unbekannt.
- `crossposted_views` und `facebook_views` liefert Meta für dieses Konto nicht.

---

## 1. Das Ergebnis in Kürze

1. **Der Account hat seit dem Profidebüt am 28.11. zum ersten Mal ein funktionierendes Format gefunden:
   Adem spricht in die Kamera und erzählt seine Geschichte.** Diese sieben Reels (29.11.–08.12.) haben
   doppelt so lange Wiedergabezeit, fünfmal so viele Kommentare und doppelt so viele Shares wie die
   Trainingsclips davor, bei gleicher Reichweite.
2. **Reichweite ist nicht das Problem.** Ein Reel erreicht im Median 2.210 Konten, das sind 1,96 Konten
   pro Follower. 92 % der erreichten Konten sind Nicht-Follower. Instagram zeigt die Beiträge also Fremden.
3. **Das Problem ist, was danach passiert:** Fremde bleiben nicht hängen (Skip-Rate 56 %, die Hälfte
   wischt sofort weiter), sie teilen kaum (0,14 % der Erreichten) und sie speichern nichts (0,07 %). Der
   Account gewinnt deshalb pro Tag 0–2 Follower, außer an Kampftagen.
4. **Zielgruppe stimmt geografisch perfekt für Sindelfingen/Böblingen/Stuttgart – aber Göppingen fehlt
   komplett.** Von 698 nach Stadt zugeordneten Followern kommen 4 aus Göppingen. Dort ist der Kampf.
5. **Das Profil wandelt Besucher schlecht in Follower um.** Der Comeback-Beitrag brachte 168 Profilbesuche
   und 4 Follower (2,4 %). In der Bio fehlen Kampftermin, Ort und ein Link. Profil-Link-Klicks in 30
   Tagen: 0.
6. **Stories sind der unterschätzte Hebel:** 21.465 Story-Aufrufe und 109 Story-Antworten in 30 Tagen bei
   1.127 Followern. Die bestehende Community ist eng, sie wird nur nicht gezielt genutzt.
7. **Strategie:** Ein roter Faden („Der Weg nach Göppingen") mit vier Säulen, drei Reels pro Woche statt
   täglich, jedes Reel mit Text-Hook in der ersten Sekunde, eine Erklär-Reihe für Laien (für Saves), Profil
   umbauen, Göppingen gezielt bespielen. Alles in 10 Stunden pro Woche.

---

## 2. Wo der Account steht (Stand 09.12.2026)

| Kennzahl | Wert | Einordnung |
|---|---|---|
| Follower | 1.127 (23.11.: 1.104) | +23 in 16 Tagen |
| Netto-Follower letzte 30 Tage | +31 (50 neue, 19 verlorene) | 22 der 50 kamen am 29.11.–01.12. (nach dem Kampf) |
| Beiträge im Raster | 37 | Nach der Aufräumaktion; API liefert 128, davon 93 alte Reels (2021–2025), die nicht im Raster stehen |
| Erreichte Konten (30 Tage) | 9.612 | davon 8.860 Nicht-Follower (92 %) |
| Reichweite nach Format (30 Tage) | Reels 8.806 · Stories 1.885 · Bilder 914 · Karussell 91 | Reels sind der Reichweiten-Motor |
| Aufrufe (30 Tage) | 66.003 | Reels 40.818 · **Stories 21.465** · Bilder 3.464 |
| Interaktionen (30 Tage) | 3.037 | Reels 1.691 · **Stories 1.203** · Bilder 143 |
| Shares (30 Tage) | 82 | 0,85 % der Erreichten |
| Saves (30 Tage) | 18 | 0,19 % der Erreichten |
| Story-Antworten (30 Tage) | 109 | Hohes Vertrauen der bestehenden Follower |
| Profil-Link-Klicks (30 Tage) | 0 | Kein Link, kein Ziel |

**Begriffe kurz erklärt:** *Reichweite* = wie viele verschiedene Konten einen Beitrag gesehen haben.
*Reichweite pro Follower* = Reichweite geteilt durch Followerzahl; über 1 heißt, der Beitrag läuft über
den eigenen Kreis hinaus. *Shares* = jemand schickt den Beitrag per Direktnachricht weiter; das ist für
Instagram das stärkste Signal, einen Beitrag auch anderen Fremden zu zeigen. *Saves* = jemand speichert
den Beitrag, um ihn wiederzufinden; das zeigt Instagram, dass der Inhalt nützlich ist. *Skip-Rate* =
Anteil der Zuschauer, die ein Reel in den ersten Sekunden weggewischt haben. *Watchtime* =
durchschnittliche Wiedergabezeit pro Zuschauer.

### Zielgruppe

- **Alter:** 25–34 Jahre stellen 57 % der Follower (624 von 1.089), 18–24 weitere 14 %, 35–44 17 %.
- **Geschlecht:** 55 % männlich, 12 % weiblich, 32 % unbekannt. Bei den aktiv Interagierenden ist der
  Männeranteil mit 59 % noch höher.
- **Land:** 874 von 1.070 zugeordneten Followern aus Deutschland (82 %). Türkei 17, Schweiz 11, USA 11.
- **Städte (Follower):** Sindelfingen 202, Böblingen 86, Stuttgart 86, Holzgerlingen 22, Herrenberg 17,
  Magstadt 17, Ludwigsburg 15, München 15, Leinfelden-Echterdingen 14, Leonberg 13. **Göppingen: 4.**
  Grob 570 der 698 nach Stadt gelisteten Follower (82 %) sitzen im Raum Böblingen/Stuttgart.
- **Städte (Interagierende):** Sindelfingen 162, Böblingen 65, Stuttgart 55. Göppingen 9.

**Befund:** Der regionale Kern ist da und er interagiert. Die Zielgruppe „Menschen aus der Region, auch
ohne Boxbezug" ist beim Alter (25–34) und Ort (Sindelfingen/Böblingen) getroffen. Was fehlt: Frauen
(12 %) und Göppingen.

---

## 3. Befunde mit Belegen

### 3.1 Referenzwerte: Median je Beitragstyp, letzte 90 Tage (10.09.–09.12.)

| Reels (n = 13) | Median | Spanne |
|---|---|---|
| Reichweite | 2.210 | 1.064 – 3.488 |
| Reichweite pro Follower | 1,96 | 0,94 – 3,09 |
| Aufrufe | 4.146 | 2.112 – 6.812 |
| Shares | 4 | 0 – 22 |
| Shares pro erreichtem Konto | 0,14 % | 0 – 0,68 % |
| Saves | 2 | 0 – 5 |
| Saves pro erreichtem Konto | 0,07 % | 0 – 0,21 % |
| Ø Wiedergabezeit | 6,9 s | 5,3 – 34,6 s |
| Skip-Rate | 56 % | 47 – 62 % |
| Likes | 127 | 52 – 288 |
| Kommentare | 5 | 1 – 62 |

| Bilder (n = 3, dünne Referenz) | Median |
|---|---|
| Reichweite | 1.024 (Spanne 896 – 5.387) |
| Shares | 1 (der Comeback-Beitrag allein: 31) |
| Saves | 0 |

Ohne die beiden vorläufigen Reels vom 07./08.12. (jünger als 48 h) liegt die Referenz bei Reichweite **2.279**
und Wiedergabezeit **9,2 s** (n = 11); `scripts/kennzahlen.py` rechnet so.

Zum Vergleich der Stand vom 23.11., vor der Aufräumaktion, alle Reels aus 2026 (n = 49): Median-Reichweite
**1.760**, Median Shares **2**, Median Wiedergabezeit **6,1 s**. Die Löschungen haben die Referenz um rund
ein Viertel nach oben geschoben. Die echte Ausgangslage des Accounts liegt also eher bei 1.750 erreichten
Konten pro Reel.

### 3.2 Trainingsclips vs. persönliche Reels: der wichtigste Befund

Bis zum 21.11. bestanden die Reels aus Trainingsclips mit Musik und kurzer Caption („Iron sharpens Iron",
„Go with the Flow"). Ab dem 29.11. spricht Adem in die Kamera oder erzählt eine persönliche Geschichte.

| Median | Trainingsclips (n = 6, 13.09.–21.11.) | Persönliche Reels (n = 7, 29.11.–08.12.) |
|---|---|---|
| Reichweite | 2.245 | 2.147 |
| Ø Wiedergabezeit | 5,8 s | **12,8 s** |
| Shares | 1,5 | **4** |
| Shares pro erreichtem Konto | 0,08 % | **0,21 %** |
| Kommentare | 2,5 | **14** |
| Likes | 119 | 149 |
| Saves | 2 | 2 |
| Skip-Rate | 53 % | 60 % |

**Befund:** Gleiche Reichweite, aber die Zuschauer bleiben mehr als doppelt so lange, kommentieren fünfmal
so oft und teilen zweieinhalbmal so oft. Die beiden stärksten Beiträge der 90 Tage nach Shares sind beide
persönlich:

- [Debüt gewonnen + Ankündigung Göppingen](https://www.instagram.com/reel/DgXdbeLg9_O/) (30.11.): Reichweite
  3.250, **22 Shares**, **62 Kommentare**, 288 Likes, Wiedergabezeit 13,8 s.
- [Vor drei Jahren bin ich gescheitert](https://www.instagram.com/reel/DgfER1DgrlD/) (03.12.): Reichweite
  2.147, **13 Shares**, 15 Kommentare, Wiedergabezeit 12,8 s.
- Dazu das Bild [COMEBACK](https://www.instagram.com/p/De99sd3Aojc/) (26.10.): Reichweite **5.387**
  (4,8 pro Follower), **31 Shares**, 23 Kommentare, 168 Profilbesuche. Bester Beitrag der 90 Tage.

**Aber:** Die Skip-Rate ist bei den persönlichen Reels sogar höher (60 % statt 53 %). Wer bleibt, bleibt
lange; aber mehr Leute wischen in den ersten Sekunden weg. **Hypothese:** Ein Trainingsclip hat in der
ersten Sekunde Bewegung, ein Talking-Head hat ein Gesicht ohne Kontext. Es fehlt der Einstieg („Hook"),
der in einer Sekunde sagt, worum es geht. **Prüfung:** siehe Test T1 in Abschnitt 6.

**Zweiter Hinweis:** Die zwei jüngsten Reels ([Waage](https://www.instagram.com/reel/DgpJrA4A6BY/),
07.12., und [Treppenläufe](https://www.instagram.com/reel/DgsCJRPgjlK/), 08.12.) liegen mit 1.695 und
1.064 Reichweite, 6–7 s Wiedergabezeit und 52–70 Likes deutlich unter dem Median. Beide sind noch nicht
endgültig (unter 48 h). **Hypothese:** Beide sind kurze Alltagsbeobachtungen ohne Bezug zum Kampf und ohne
klare Aussage für Fremde; außerdem war das der 6. und 7. Beitrag in 10 Tagen. **Prüfung:** siehe T4.

### 3.3 Shares: was weitergeschickt wird

Die fünf Beiträge mit den meisten Shares in 90 Tagen:

| Beitrag | Shares | Shares/Reichweite | Thema |
|---|---|---|---|
| [COMEBACK](https://www.instagram.com/p/De99sd3Aojc/) 26.10. | 31 | 0,58 % | Ankündigung Profidebüt, Team |
| [Debüt gewonnen](https://www.instagram.com/reel/DgXdbeLg9_O/) 30.11. | 22 | 0,68 % | Sieg, nächster Kampf |
| [Vor drei Jahren gescheitert](https://www.instagram.com/reel/DgfER1DgrlD/) 03.12. | 13 | 0,61 % | Scheitern, kleine Schritte |
| [Iron sharpens Iron](https://www.instagram.com/reel/DdPYP7ZgDyx/) 13.09. | 13 | 0,37 % | Sparring-Clip |
| [Angst gehört dazu](https://www.instagram.com/reel/DghfURQAOgc/) 04.12. | 5 | 0,21 % | Umgang mit Angst |

**Befund:** Geteilt wird, was eine Nachricht hat, die man jemandem weiterschicken kann: „Er kämpft
wieder", „Er hat gewonnen", „Das mit dem Scheitern musst du sehen". Reine Technik-Clips liegen bei 0–2
Shares. Vier der sechs Trainingsclips der letzten 90 Tage haben 0–2 Shares.

Zum Maßstab: Bei 0,14 % Shares pro erreichtem Konto im Median liegt der Account weit unter dem, was nötig
wäre, damit Instagram die Beiträge aggressiv weiterverteilt. Die drei besten Beiträge liegen bei 0,6 %.
Das ist die Latte, die jeder Beitrag erreichen sollte.

### 3.4 Watchtime und Skip-Rate: der Hook fehlt

- Median-Wiedergabezeit über alle 13 Reels: **6,9 s**. Trainingsclips: 5,3–9,2 s. Persönliche Reels: 6–35 s.
- Skip-Rate über alle Reels: **47–62 %**, Median 56 %. Kein einziges Reel unter 46 %.
- Der Ausreißer: [Profidebüt in voller Länge](https://www.instagram.com/reel/DgUpfjuADXT/) (29.11.) mit
  **34,6 s** Wiedergabezeit und 103.931 s Gesamt-Wiedergabezeit (fast 29 Stunden). Ein vollständiger Kampf
  wird lange geschaut, obwohl die Reichweite mit 2.369 nur Median ist.

**Befund:** Mehr als die Hälfte der Zuschauer entscheidet in den ersten Sekunden gegen das Reel, egal ob
Trainingsclip oder Talking-Head. **Hypothese:** Kein Reel hat in der ersten Sekunde einen eingeblendeten
Satz, der sagt, warum man weiterschauen soll. Das ist der größte einzelne Hebel. **Prüfung:** T1.

### 3.5 Saves: praktisch null

- 30-Tage-Summe: 18 Saves bei 9.612 erreichten Konten.
- Bestes Reel der 90 Tage: 5 Saves ([Angst gehört dazu](https://www.instagram.com/reel/DghfURQAOgc/)).
- Historisch (Stand 23.11.) hatten zwei Reels im Januar 2026 die besten Save-Werte des Accounts: „Der
  Konter-Uppercut" (11 Saves bei 2.090 Reichweite) und „Same Business, different day" (6 Saves). **Beide
  wurden bei der Aufräumaktion entfernt.** Vermutlich, weil sie nur 75 Likes hatten.

**Befund:** Es gibt keinen Inhalt, den man sich merken will. Saves entstehen bei Erklärungen, Anleitungen,
Listen. Der Account hat (nach der Löschung) kein einziges Erklär-Reel mehr. Für die Zielgruppe „Menschen,
die bisher wenig mit Boxen zu tun haben" ist genau das die Lücke.

### 3.6 Stories: eng, aber ungenutzt

- 21.465 Story-Aufrufe, 1.885 erreichte Konten, 1.203 Interaktionen, **109 Antworten** in 30 Tagen.
- Das ist ein Drittel aller Aufrufe und 40 % aller Interaktionen des Accounts, bei einem Format, das nur
  Follower sehen.

**Befund:** Die bestehenden Follower sind nah dran und antworten. Stories erreichen keine Fremden, aber
sie sorgen dafür, dass die eigenen Follower neue Reels in den ersten Minuten sehen und liken, was Instagram
als Startsignal wertet. Außerdem sind sie der direkte Draht für Ticketverkauf und Fragen.

### 3.7 Profil: Besucher werden keine Follower

- Comeback-Bild: 168 Profilbesuche, 4 Follows (2,4 %). Die anderen beiden Bilder: 23 und 22 Profilbesuche,
  1 und 0 Follows.
- Bio am 09.12.: „Professional Boxer 🥊 Team @firatarslanofficiall Sindelfingen 🏠". Am 23.11. stand dort
  nur „Welcome 🤗". Die Änderung geht in die richtige Richtung.
- Es fehlen: der Kampftermin, der Ort, ein Grund zu folgen, ein Link (Tickets, Infos). Profil-Link-Klicks
  in 30 Tagen: 0.
- Nur 16 Reels aus 2026 stehen im Raster; 93 alte Reels (2021–2025) liegen im Reels-Tab ohne Raster-Bezug.

**Befund:** Wer über ein Reel auf das Profil kommt, findet keine Antwort auf „Warum folgen?" und keinen
nächsten Schritt. Das ist bei 92 % Nicht-Follower-Reichweite die undichteste Stelle.

### 3.8 Aufräumaktion zwischen 23.11. und 09.12.

- 62 Beiträge entfernt oder archiviert, darunter alle 16 Reels vom Januar 2026 und 20 Reels aus
  August–Oktober 2026.
- Entfernt wurden tendenziell die schwächeren (Median-Reichweite der entfernten 2026-Beiträge: 1.580;
  der behaltenen: 2.246). Aber nach Likes sortiert, nicht nach Signal: Die beiden Save-stärksten Reels
  des Accounts sind weg.

**Befund:** Die Entscheidung ist nachvollziehbar (klareres Raster, neuer Fokus), kostet aber Historie und
hat zwei der wertvollsten Beiträge mitgenommen. **Empfehlung:** nichts mehr löschen. Wenn das Raster
stören soll, archivieren statt löschen, und vorher Saves und Shares anschauen, nicht Likes.

### 3.9 Hashtags und Einordnung

- Fast jeder Beitrag trägt `#mma`. Adem boxt. Instagram muss den Account einem Thema zuordnen können, um
  ihn passenden Leuten zu zeigen; MMA verwässert das.
- Die Captions bis November bestanden aus 2–5 Wörtern plus Hashtags. Instagram liest Captions wie
  Suchbegriffe; „Profiboxer Sindelfingen" oder „Boxkampf Göppingen" kam bis zum 30.11. nirgends vor.
- Göppingen taucht in 90 Tagen in genau einer Caption als Hashtag auf (25.10.) und zweimal als Text
  (30.11., 01.12.).

### 3.10 Frequenz

- September–November: 1–2 Beiträge pro Woche (nach Löschungen sichtbar; vorher bis zu 10 im Monat).
- 29.11.–08.12.: 7 Reels in 10 Tagen.
- Follower-Zugang pro Tag: 0–5 an normalen Tagen, 7/6/9 an den drei Tagen nach dem Kampf.

**Befund:** Der Account wächst ereignisgetrieben, nicht aus dem laufenden Content. Die tägliche Frequenz
seit dem Kampf ist mit 10 Stunden pro Woche nicht zu halten und hat die letzten beiden Reels (vorläufig)
nicht besser gemacht.

---

## 4. Diagnose: An welcher Stufe hakt das Wachstum?

Instagram-Wachstum ist eine Kette: **Reichweite → Hängenbleiben → Weiterschicken → Profil → Folgen →
Bleiben.** Die Daten zeigen, wo die Kette reißt:

| Stufe | Status | Beleg |
|---|---|---|
| Reichweite bei Fremden | **funktioniert** | 92 % Nicht-Follower, 1,96 Konten pro Follower |
| Hängenbleiben (Hook, Watchtime) | **gebrochen** | Skip 56 %, Watchtime 6,9 s |
| Weiterschicken (Shares) | **gebrochen**, mit Ausnahmen | 0,14 % Median, die Geschichten-Reels 0,6 % |
| Nützlich sein (Saves) | **nicht vorhanden** | 18 Saves in 30 Tagen |
| Profil → Folgen | **gebrochen** | 2,4 % Follow-Rate bei Profilbesuchen, 0 Link-Klicks |
| Bleiben (Stories, Community) | **funktioniert** | 109 Story-Antworten, 19 Unfollows in 30 Tagen |
| Durchhaltbarkeit | **gefährdet** | 7 Reels in 10 Tagen bei 10 h/Woche |

Die Strategie setzt also nicht auf „mehr Reichweite", sondern auf **drei Reparaturen**: Hook, Nutzen
(Saves) und Profil. Und auf einen Rahmen, der mit 10 Stunden pro Woche bis zum 06.02. hält.

---

## 5. Strategie bis zum 06.02.2027

### 5.1 Ziel und Kennzahlen

**Ziel:** Bis zum Kampf eine regionale Öffentlichkeit aufbauen, die Boxen über Adem versteht und am 06.02.
in Göppingen in der Halle sitzt oder mitfiebert.

Kennzahlen, gemessen als Median der jeweils letzten 4 Wochen, Prüfung jeden Freitag:

| Kennzahl | Heute (Median) | Ziel bis 06.02. |
|---|---|---|
| Shares pro erreichtem Konto (Reels) | 0,14 % | ≥ 0,5 %, Ziel 1 % |
| Ø Wiedergabezeit (Reels) | 6,9 s | ≥ 12 s |
| Skip-Rate (Reels) | 56 % | < 50 % |
| Saves pro Erklär-Reel | 0–2 | ≥ 5 |
| Reichweite pro Follower (Reels) | 1,96 | ≥ 2,5 |
| Profil-Link-Klicks (30 Tage) | 0 | ≥ 50 |
| Follower aus Göppingen | 4 | ≥ 50 |
| Netto-Follower (nur Kontext) | +31 / 30 Tage | Richtwert +200 bis zum Kampf |

Followerzahl bleibt Kontext, kein Erfolgsmaß. Wenn Shares und Watchtime steigen, kommen Follower nach.

### 5.2 Positionierung in einem Satz

> **Adem Kartal: Profiboxer aus Sindelfingen, Vollzeitjob, Comeback nach acht Jahren. Er nimmt dich mit auf
> den Weg nach Göppingen und erklärt dir das Boxen so, dass du am 06.02. verstehst, was im Ring passiert.**

Das ist der rote Faden für jeden Beitrag. Wer nach 15 Sekunden nicht weiß, dass es um einen Kampf am 06.02.
in Göppingen geht, hat ein Reel ohne Ziel gesehen.

### 5.3 Vier Säulen

Säulen sind die wiederkehrenden Themen. Jeder Beitrag gehört zu genau einer.

| Säule | Anteil | Zweck (Signal) | Beispiele |
|---|---|---|---|
| **1. Der Weg nach Göppingen** | 40 % | Reichweite, Follows, Spannung | Countdown, Trainingsalltag, Gegner, Gewicht machen, Fight Week |
| **2. Boxen erklärt** | 25 % | Saves, Einordnung als Box-Account | „Warum bewegt ein Boxer den Kopf?", „Wie wird ein Kampf gewertet?", „Was macht ein Konter-Uppercut?" |
| **3. Mensch Adem** | 20 % | Shares, Kommentare | Angst, Scheitern, Vollzeitjob + Profi, Waage, Familie |
| **4. Region und Team** | 15 % | Lokale Reichweite, Göppingen | Gym, Trainer, Trainingspartner, EWS Arena, Fans, lokale Presse |

### 5.4 Formate und ihre Rolle

- **Reels (3 pro Woche, 30–60 s):** der Reichweiten-Motor. Talking-Head mit Trainings-Bildern dazwischen
  („B-Roll" = Zwischenschnitte). Immer mit Text-Hook in der ersten Sekunde und Untertiteln.
- **Karussell (1 alle zwei Wochen):** ein Erklär-Thema zum Durchwischen, 5–7 Bilder mit je einem Satz. Zweck:
  Saves. Testet, ob „Boxen erklärt" als Karussell besser gespeichert wird als als Reel.
- **Stories (täglich 2–4):** Umfrage, Frage-Sticker, Blick ins Training, Countdown-Sticker auf den 06.02.
  Zweck: Follower binden, erste Likes auf neue Reels holen, Tickets.
- **Broadcast-Kanal „Weg nach Göppingen":** ein Kanal, in dem nur Adem schreibt und alle Abonnenten eine
  Nachricht bekommen (wie ein Newsletter in Instagram). Für Ticket-Infos, Kampftag-Updates, Sparring-Termine.
  Die 109 Story-Antworten zeigen, dass die Leute das annehmen.
- **Kein Einzelbild mehr ohne Anlass.** Bilder erreichen im Median 1.024 Konten, Reels 2.210. Ausnahme:
  Ankündigungen wie das Comeback-Bild, die geteilt werden.
- **Live (1×, in der Fight Week):** Fragen aus der Community beantworten, 20 Minuten.

### 5.5 Phasenplan (58 Tage)

**Phase 1 · 10.–23.12. · Fundament**
- Profil umbauen (5.6), drei Beiträge anpinnen: Debüt-gewonnen-Reel, Comeback, „Angst gehört dazu".
- Highlights anlegen: „Debüt 28.11.", „Weg nach Göppingen", „Boxen erklärt".
- Erste Reels mit Hook-Test (T1): 3 Reels, davon 1 „Boxen erklärt".
- Broadcast-Kanal eröffnen, in Story und Reel ankündigen.
- Beitragsideen: „58 Tage bis Göppingen: so sieht meine erste Woche aus" · „Warum bewegt ein Boxer den
  Kopf? In 30 Sekunden" · „Was ich am Abend nach meinem Debüt gefühlt habe" · „Ein Trainingstag:
  5:30 Uhr bis 21 Uhr in 45 Sekunden".

**Phase 2 · 24.12.–03.01. · Feiertage, leichter Modus**
- 1–2 Reels, Stories täglich. „Training an Heiligabend" (Säule 1), „Was ich 2026 gelernt habe" (Säule 3).
- Zeit für Vorproduktion: 4 Erklär-Reels am Stück drehen.

**Phase 3 · 04.–24.01. · Aufbau**
- 3 Reels/Woche. Gegner-Bekanntgabe als eigenes Reel (sobald offiziell): „Mein Gegner: was ich über ihn
  weiß" ist das Comeback-Bild-Muster, das 31 Shares brachte.
- Tickets: Link in Bio, ein Reel „So kommst du am 06.02. in die EWS Arena", Story-Serie mit Link-Sticker.
- Collab-Beiträge (ein Beitrag erscheint gleichzeitig auf zwei Profilen): mit dem Gym, mit
  @firatarslanofficiall, mit dem Veranstalter, mit einem Trainingspartner. Jeder Collab bringt die
  Follower des anderen als Erstkontakt.
- Göppingen: Besuch der EWS Arena als Reel mit Standort-Tag Göppingen; Göppinger Accounts (Stadt, Sportvereine,
  Lokalpresse) in Kommentaren und per DM ansprechen; Hashtags `#göppingen #ewsarena`.
- Lokale Presse anschreiben: Sindelfinger Zeitung / Kreiszeitung Böblingen, NWZ Göppingen, SWR Sport
  Baden-Württemberg. Angebot: Geschichte „Vollzeitjob und Profiboxer, Comeback nach acht Jahren".
- Beitragsideen: „Gewicht machen: 3 Wochen vor dem Kampf" · „Was kostet es, Profiboxer zu sein?" ·
  „Wie kommt ein Profikampf zustande?" · „Sparring-Tag: was ich heute gelernt habe" · „Wie liest du
  einen Kampf als Zuschauer? 3 Dinge" · „Warum 4 Runden und nicht 12?" · „Was macht ein Punktrichter?".

**Phase 4 · 25.01.–06.02. · Fight Week**
- Täglich 1 Reel oder ausführliche Story: Countdown, Anreise, Wiegen, Handschuhe, Kabine (soweit erlaubt).
- 1 Live-Fragerunde (20 Min.), Mittwoch oder Donnerstag vor dem Kampf.
- Story-Umfrage: „Wer ist am Samstag in Göppingen?" (bringt Antworten, bringt Standort-Daten).
- Kampftag: 1 Story vor dem Einlauf, dann Funkstille bis nach dem Kampf.

**Phase 5 · 07.–20.02. · Nachlauf**
- Der Kampf in voller Länge als Reel oder Video (Debüt-Video: 34,6 s Wiedergabezeit, bester Wert des
  Accounts). Dazu ein Reaktionsvideo: „Was im Ring in Runde 2 passiert ist".
- Danke-Reel mit Team und Fans, Fotos aus der Halle als Karussell.
- Ankündigung: „Was kommt als Nächstes?" – der neue rote Faden.

### 5.6 Profil-Umbau (sofort)

Vorschlag für die Bio (150 Zeichen Grenze beachten):

```
Profiboxer aus Sindelfingen 🥊 Team @firatarslanofficiall
Nächster Kampf: 06.02.2027 · EWS Arena Göppingen
Boxen einfach erklärt. Komm mit auf den Weg ⬇️
```

- **Link:** eine Seite mit Tickets, Kampfinfos und Broadcast-Kanal. Instagram erlaubt bis zu fünf Links;
  der erste ist Tickets.
- **Name-Feld:** „Adem Kartal · Profiboxer Sindelfingen" (das Namensfeld ist durchsuchbar; „Profiboxer
  Sindelfingen" ist der Suchbegriff).
- **Angepinnt:** die drei Beiträge aus Phase 1.
- **Highlights:** die drei Reihen aus Phase 1, mit einheitlichen Titelbildern.

### 5.7 Bauplan für jedes Reel

1. **Sekunde 0–1:** eingeblendeter Satz, der ein Versprechen oder eine Frage ist. Nicht „Hallo zusammen".
   Beispiele: „58 Tage bis zu meinem zweiten Profikampf." · „Warum ein Boxer nie stillsteht." · „Ich habe
   einen Vollzeitjob und boxe professionell." · „Das hat mir gegen die Angst geholfen."
2. **Sekunde 1–3:** Adem spricht den ersten Satz, Gesicht nah, Blick in die Kamera, Bewegung im Bild
   (gehen, Handschuhe an, im Gym).
3. **Mitte:** eine Aussage, ein Beispiel, ein Bild aus dem Training dazu.
4. **Ende:** ein Satz, den man weiterschicken will („Schick das jemandem, der gerade neu anfängt") oder
   eine Frage für die Kommentare („Wer ist am 06.02. in Göppingen?").
5. **Immer:** Untertitel (viele schauen ohne Ton), Kampftermin als Textzeile oder in der Caption,
   Caption mit 2–3 vollständigen Sätzen und den Wörtern „Profiboxer", „Sindelfingen", „Göppingen".
6. **Hashtags:** 4–6, immer `#boxen #profiboxen #sindelfingen #böblingen #stuttgart`, bei Kampfbezug
   `#göppingen`. **`#mma` weglassen.**
7. **Länge:** 30–60 s. Vollständige Kämpfe als Ausnahme länger.
8. **Trial Reels nutzen:** Instagram kann ein Reel zuerst nur Nicht-Followern zeigen, als Test. Für
   Erklär-Reels geeignet, um zu sehen, ob Fremde hängenbleiben, ohne die eigenen Follower zu überfrachten.

### 5.8 Wochenplan für 10 Stunden

| Wann | Was | Zeit |
|---|---|---|
| Montag | Themen der Woche festlegen (3 Reels, 1 Story-Idee pro Tag), Fragen aus Kommentaren und Story-Antworten sammeln | 0,5 h |
| Ein Drehblock (z. B. Samstag nach dem Training) | 3 Talking-Heads à 2–3 Takes, 10 Minuten B-Roll im Gym, Fotos für Karussell | 2 h |
| Di / Do / Sa | Schnitt je 40 Min. (Untertitel, Hook-Text, Musik leise), posten 11–13 Uhr oder 18–20 Uhr | 2 h |
| Täglich | 2–4 Stories (10 Min.) | 1,2 h |
| Täglich außer Sonntag | 20 Min. Community: Kommentare in der ersten Stunde nach dem Post beantworten, DMs, 5–10 regionale Accounts kommentieren | 2 h |
| Freitag | Zahlen-Check: Abruf in der Umgebung „instagram", `scripts/kennzahlen.py`, fünf Kennzahlen notieren | 0,5 h |
| Puffer | Collab abstimmen, Presse, Göppingen-Termin | 1,8 h |

Hinweis: Das Repo enthält Skills für den Schnitt (reel-schnitt) und für Reel-Texte (reel-text); beides
spart im Schnitt-Block Zeit.

### 5.9 Kooperationen, die Reichweite in der Region bringen

1. **Collab-Beiträge** (gemeinsamer Beitrag auf zwei Profilen) mit Gym, Trainer, Trainingspartnern und
   dem Veranstalter. Jeder Collab erreicht die Follower des Partners direkt.
2. **Göppingen aktiv bespielen:** Standort-Tag, Arena-Besuch, Göppinger Vereine und Lokalpresse markieren,
   im Vorfeld dort kommentieren.
3. **Lokale Presse** mit einer fertigen Geschichte versorgen (Vollzeitjob, Comeback nach acht Jahren,
   Sieg gegen einen Gegner mit über 60 Profikämpfen).
4. **Arbeitgeber und Vereine in Sindelfingen** als Ticket-Multiplikatoren (Story-Erwähnung gegen Erwähnung).

---

## 6. Hypothesen und wie wir sie prüfen

| Nr. | Hypothese | Test | Erfolg, wenn |
|---|---|---|---|
| T1 | Ein eingeblendeter Hook-Satz in Sekunde 0–1 senkt die Skip-Rate | 6 Reels in Phase 1/3: 3 mit, 3 ohne Hook-Text, sonst gleich gebaut | Skip-Rate der Hook-Reels im Median ≥ 6 Punkte niedriger |
| T2 | Erklär-Inhalte für Laien bringen Saves | 4 „Boxen erklärt"-Reels bis 24.01. | Median ≥ 5 Saves (heute 2) |
| T3 | Karussell schlägt Reel bei Saves für Erklär-Inhalte | Gleiches Thema je 1× als Karussell und 1× als Reel | Saves pro erreichtem Konto beim Karussell höher |
| T4 | 3 Reels/Woche bringen pro Reel mehr Reichweite als tägliches Posten | Reichweite pro Reel in Phase 3 vs. 29.11.–08.12. | Median-Reichweite ≥ 2.500 |
| T5 | Standort-Tag Göppingen und Göppinger Markierungen bringen Göppinger Follower | Demografie monatlich (`demographics.json`) | Göppingen von 4 auf ≥ 20 bis Ende Januar |
| T6 | Bio mit Termin + Link erhöht die Follow-Rate bei Profilbesuchen | Profilbesuche/Follows der nächsten Feed-Beiträge (nur dort messbar) | Follow-Rate > 5 % (heute 2,4 %) und Link-Klicks > 0 |
| T7 | Ein weiterschickbarer Schlusssatz erhöht Shares | 6 Reels mit, 6 ohne Aufforderung | Shares pro erreichtem Konto im Median ≥ 0,3 % |

Jeder Test wird mit `scripts/kennzahlen.py` nach dem Freitags-Abruf ausgewertet, Beiträge unter 48 h
bleiben draußen.

---

## 7. Was weglassen

- **Tägliches Posten.** Nicht haltbar, bisher ohne Mehrwert pro Beitrag.
- **Trainingsclips ohne Aussage** („Heavy bag 🥊"). 0–2 Shares, 5 s Wiedergabezeit. Trainingsbilder
  gehören als Zwischenschnitt in ein Reel mit Aussage, nicht als eigener Beitrag.
- **Einzelbilder ohne Anlass.** Halbe Reichweite der Reels, keine Saves.
- **`#mma` und englische Floskel-Captions.** Verwässern Thema und Suche.
- **Weitere Löschungen.** Historie und Save-Signale gehen verloren.
- **Follower-Zahl als Erfolgsmaß, Follower kaufen, Follow-for-Follow.** Schadet der Reichweite.

---

## 8. Die nächsten 7 Tage (Quick Wins)

1. **Bio, Name-Feld, Link** nach 5.6 umbauen. (30 Min.)
2. **Drei Beiträge anpinnen**, drei Highlights anlegen. (30 Min.)
3. **Broadcast-Kanal „Weg nach Göppingen"** eröffnen und in einer Story ankündigen. (15 Min.)
4. **Die 62 Kommentare** unter dem Debüt-Reel vom 30.11. und die Kommentare der Dezember-Reels beantworten,
   soweit noch offen. (45 Min.)
5. **Erstes Reel nach Bauplan 5.7:** „58 Tage bis Göppingen" mit Hook-Text. Zweites: „Warum bewegt ein
   Boxer den Kopf?" (Erklär-Reel, Trial Reel). Drittes: „Was mir gegen die Angst geholfen hat, Teil 2".
6. **`#mma` aus allen künftigen Captions streichen**, `#göppingen` bei Kampfbezug ergänzen.
7. **Nächste Sitzung in der Cloud-Umgebung „instagram" starten**, damit der Datenabruf wieder läuft, und
   am Freitag, 18.12., die erste Kennzahlen-Prüfung machen.

---

## 9. Glossar

- **Reichweite:** Anzahl verschiedener Konten, die einen Beitrag gesehen haben. Schätzwert von Meta.
- **Aufrufe (Views):** Wie oft ein Beitrag abgespielt wurde, Mehrfachaufrufe eingeschlossen.
- **Reichweite pro Follower:** Reichweite geteilt durch Followerzahl. Über 1 = Beitrag läuft über die
  eigenen Follower hinaus.
- **Shares (Teilen):** Beitrag per Direktnachricht weitergeschickt. Stärkstes Signal für Instagram, einen
  Beitrag Fremden zu zeigen.
- **Saves (Speichern):** Beitrag gespeichert. Signal für „nützlich".
- **Watchtime:** durchschnittliche Wiedergabezeit pro Zuschauer.
- **Skip-Rate:** Anteil der Zuschauer, die in den ersten Sekunden weggewischt haben.
- **Hook:** die erste Sekunde eines Reels; der Grund, nicht weiterzuwischen.
- **B-Roll:** Zwischenschnitte (Trainingsbilder), die unter die Stimme gelegt werden.
- **Collab-Beitrag:** ein Beitrag, der auf zwei Profilen gleichzeitig erscheint und beide Followerschaften
  erreicht.
- **Broadcast-Kanal:** Instagram-Kanal, in dem nur der Betreiber schreibt und alle Abonnenten die Nachricht
  bekommen.
- **Trial Reel:** ein Reel, das Instagram zuerst nur Nicht-Followern zeigt; Testlauf ohne Risiko.
- **Median:** der mittlere Wert; die Hälfte der Beiträge liegt darüber, die Hälfte darunter. Robuster als der
  Durchschnitt gegen einzelne Ausreißer.
