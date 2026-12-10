# Strategie auf einer Seite und Maßnahmenplan bis 06.02.2027

Ergänzt `2026-12-10_analyse-und-strategie.md`. Stand: 10.12.2026. Kampf: Samstag, 06.02.2027, EWS Arena
Göppingen. Das sind 58 Tage, acht Wochen.

## 1. Die Strategie in Entscheidungen

Eine Strategie ist eine Reihe von Entscheidungen, nicht eine Liste von Beobachtungen. Das sind unsere:

| Entscheidung | Wir tun | Wir lassen |
|---|---|---|
| **Ziel** | Am 06.02. sitzen Menschen aus der Region in der Halle, die wissen, wer Adem ist. Danach wächst der Account weiter, weil er ein Thema hat. | Followerzahl als Ziel. |
| **Zielgruppe** | 25–40 Jahre, Kreis Böblingen, Stuttgart und Göppingen, keine Boxkenntnisse nötig. | Die Boxszene bundesweit, MMA-Publikum. |
| **Kernbotschaft** | „Der Nachbar aus Sindelfingen, der nebenbei Profiboxer wurde, nimmt dich mit und erklärt dir seinen Sport." | Hochglanz-Athlet, Motivationssprüche ohne Geschichte. |
| **Wette 1: Gesicht vor Technik** | Jedes Reel zeigt Adem mit Gesicht und einer Aussage. Trainingsbilder sind Zwischenschnitt. Beleg: doppelte Wiedergabezeit, fünffache Kommentare (Analyse 3.2). | Trainingsclips mit Musik und ohne Aussage. |
| **Wette 2: Erklären für Laien** | Eine feste Reihe „Boxen erklärt" in 30 Sekunden, dazu alle zwei Wochen ein Karussell. Ziel: Saves und Zuschauer, die am 06.02. verstehen, was sie sehen. | Fachsprache, Technik für Boxer. |
| **Wette 3: Göppingen erobern** | Standort-Tag, Arena-Besuch, Göppinger Accounts und Lokalpresse aktiv ansprechen, Ticket-Link ab Januar. Beleg: 4 Follower aus Göppingen. | Hoffen, dass Göppingen von allein kommt. |
| **Frequenz** | Montag bis Freitag ein Reel, Samstag Drehtag, Stories täglich. Bedingung: ein Drehblock liefert alle fünf Reels, jedes mit Hook-Text und Untertiteln. | Posten ohne Hook-Text und Caption, weil die Zeit fehlt. |
| **Profil** | Bio mit Termin, Ort und Link; drei angepinnte Beiträge; Broadcast-Kanal. | Bio ohne Grund zu folgen. |
| **Erfolgsmaß** | Shares pro erreichtem Konto, Wiedergabezeit, Saves der Erklär-Beiträge, Göppinger Follower, Link-Klicks. Jeden Freitag geprüft. | Likes, Followerzahl. |
| **Nicht anfassen** | Keine Löschungen mehr, kein `#mma`, keine gekauften Follower, kein Follow-for-Follow. | |

### Warum Montag bis Freitag und nicht drei Reels pro Woche

Die Daten zeigen keine Strafe fürs tägliche Posten: In der Woche nach dem Debüt (29.11.–04.12.) lagen die
Reels bei 1.522 bis 3.250 erreichten Konten, Median 2.335, also nicht unter den Trainingsclips davor
(Median 2.245). Mehr Reels sind mehr Chancen, bei Fremden ausgespielt zu werden. Die Empfehlung „drei
pro Woche" in der Analyse war eine Zeitbudget-Entscheidung, kein Datenbefund. Mit einem Drehblock am
Samstag passen fünf Reels in zehn Stunden (Rechnung in Abschnitt 4). Deshalb: **Montag bis Freitag**,
mit einer Abbruchregel: Liegt der Wochen-Median der Reichweite an zwei Freitagen hintereinander unter
1.800 oder die Wiedergabezeit unter 9 Sekunden, gehen wir auf drei Reels zurück und reparieren erst die
Qualität.

### Was „Karussell, eins alle zwei Wochen" heißt

Ein Karussell ist ein Beitrag mit mehreren Bildern zum Durchwischen (bis zu 20). Es wird gespeichert und
später wieder angeschaut, weil man es wie ein Spickzettel nutzen kann. Für uns: ein Erklär-Thema auf 5–7
Folien mit je einem Satz, Foto oder Standbild aus dem Training dahinter, Adems Gesicht auf der ersten
Folie. Jeden zweiten Donnerstag zusätzlich zum Reel. Nur alle zwei Wochen, weil es dafür noch keine
Referenzwerte gibt (0 Karussells in 90 Tagen) und wir erst sehen wollen, ob es Saves bringt. Beispiel in
Abschnitt 6.

---

## 2. Follower auf Namensebene: was geht, was nicht

Die Instagram-Schnittstelle gibt **keine Follower-Liste** heraus, nur Zählwerte (neue und verlorene
Follower pro Tag). Einen täglichen Abgleich mit Namen kann kein Skript und kein erlaubtes Werkzeug aus der
API ziehen. Apps, die das versprechen, lesen den Account mit deinem Passwort aus; das verstößt gegen die
Instagram-Regeln und riskiert eine Sperre.

Was geht: der **eigene Datenexport**. Instagram liefert auf Anfrage die vollständige Follower- und
Gefolgte-Liste als Datei. Das Skript `scripts/follower_abgleich.py` liest diese Datei ein, speichert den
Stand und zeigt beim nächsten Export: neue Follower, verlorene Follower, wem du neu folgst, wer dich nicht
zurück folgt. Ablauf:

1. Instagram-App → Profil → Menü → **Deine Aktivität** → **Deine Informationen herunterladen** →
   „Einige deiner Informationen" → **Follower und Gefolgte** → Format **JSON**, Zeitraum „Gesamt".
2. Die ZIP-Datei kommt per Download-Link, meist nach wenigen Stunden, spätestens nach 48 Stunden.
3. `python3 scripts/follower_abgleich.py <datei.zip>` ausführen. Beim ersten Mal wird nur gespeichert, ab
   dem zweiten Export kommt der Vergleich.

Realistischer Takt: **einmal pro Woche** (Freitag anfordern, Wochenende auswerten). Täglich scheitert
daran, dass der Export bis zu 48 Stunden braucht. Die gespeicherten Listen liegen unter `data/follower/`
und sind per `.gitignore` vom öffentlichen Repo ausgeschlossen, weil sie Namen fremder Personen enthalten.

---

## 3. Maßnahmenplan mit Terminen

„Adem" = du machst es in der App. „Berater" = ich liefere Text, Skripte, Auswertung.

### Woche 0 · Do 10.12. – So 13.12. · Fundament

| Wann | Wer | Was | Zeit |
|---|---|---|---|
| Do 10.12. | Adem | Bio, Namensfeld und Link umstellen (Vorlage: Analyse 5.6). Link vorerst auf den Broadcast-Kanal, sobald Tickets da sind auf Tickets. | 30 min |
| Do 10.12. | Adem | Drei Beiträge anpinnen (Debüt-Reel 30.11., Comeback 26.10., „Angst" 04.12.), Highlights „Debüt", „Weg nach Göppingen", „Boxen erklärt" anlegen. | 30 min |
| Do 10.12. | Adem | Datenexport „Follower und Gefolgte" anfordern (Abschnitt 2). | 10 min |
| Fr 11.12. | Adem | Broadcast-Kanal „Weg nach Göppingen" eröffnen, in einer Story ankündigen. Offene Kommentare unter den Dezember-Reels beantworten. | 60 min |
| Fr 11.12. | Adem | Veranstalter fragen: Wann wird der Gegner offiziell? Gibt es einen Ticket-Link? Darf ich Material aus der Halle nutzen? | 15 min |
| Fr 11.12. | Berater | Fünf Reel-Skripte für Woche 1 (Abschnitt 5, liegen vor). | |
| Sa 12.12. | Adem | **Drehtag 1:** fünf Talking-Heads nach Skript, je 2–3 Takes, Handy hochkant, Gesicht nah, Gym als Hintergrund. Danach 10 Minuten Trainingsbilder (Pendeln, Pratzen, Seil, Treppen). | 2,5 h |
| So 13.12. | Adem | Schnitt Reel 1 und 2 (Hook-Text Sekunde 0–1, Untertitel, Musik leise). | 80 min |

### Woche 1 · Mo 14.12. – So 20.12. · Täglicher Rhythmus startet

| Wann | Wer | Was | Zeit |
|---|---|---|---|
| Mo 14.12. | Adem | Reel 1 „54 Tage bis Göppingen" posten, 11–13 Uhr. Danach 20 Minuten Kommentare beantworten. Stories: Countdown-Sticker auf den 06.02., Blick ins Training. | 30 min |
| Di 15.12. | Adem | Reel 2 „Warum steht ein Boxer nie still?" (Boxen erklärt). Abends Schnitt Reel 3 und 4. | 1,5 h |
| Mi 16.12. | Adem | Reel 3 „Hast du Angst, dass es wehtut?" | 30 min |
| Do 17.12. | Adem | Reel 4 „Das ist mein Team" (Gym, Trainer, Partner markieren). Abends Karussell 1 „3 Dinge, auf die du am 06.02. achten kannst" (Abschnitt 6). | 1,5 h |
| Fr 18.12. | Adem | Reel 5 „Woche 1 von 8" mit Frage an die Community. Datenexport Follower anfordern. | 40 min |
| Fr 18.12. | Berater | **Zahlen-Check 1** in der Cloud-Umgebung „instagram": Abruf, `scripts/kennzahlen.py`, fünf Kennzahlen; Entwurf Presse-Mail und Collab-Anfrage-Text. | |
| Sa 19.12. | Adem | **Drehtag 2:** fünf Reels für Woche 2 plus drei Feiertags-Reels auf Vorrat (Skripte kommen Mo 15.12.). | 3 h |
| So 20.12. | Adem + Berater | Follower-Abgleich 1 (`follower_abgleich.py`), Schnitt. | 1,5 h |

### Woche 2 · Mo 21.12. – So 27.12. · Collabs anstoßen, Feiertagsmodus ab 24.12.

| Wann | Wer | Was |
|---|---|---|
| Mo 21.12. | Adem | Collab-Anfragen per DM an Gym, Trainer, zwei Trainingspartner, Veranstalter (Textvorlage vom Berater). Ziel: je ein gemeinsamer Beitrag im Januar. |
| Mo–Mi 21.–23.12. | Adem | Reel 6–8 aus Drehtag 2. |
| Do 24.12. | Adem | Reel „Training an Heiligabend" (Säule 1). Danach bis 03.01. nur noch zwei Reels: Mo 28.12. „Was 2026 mit mir gemacht hat", Fr 01.01. „35 Tage bis Göppingen: der Plan". Stories täglich bleiben. |
| Sa 26.12. oder So 27.12. | Adem | Vorrat-Reels schneiden, Themenwünsche aus Kommentaren und Story-Antworten sammeln. |

### Woche 3 · Mo 28.12. – So 03.01. · Feiertage

| Wann | Wer | Was |
|---|---|---|
| Fr 01.01. | Berater | Zahlen-Check 2 (Reichweite, Wiedergabezeit, Shares der Wochen 1–2; Entscheidung Frequenz nach Abbruchregel). |
| Sa 02.01. | Adem | **Drehtag 3** für Woche 4. Datenexport Follower anfordern. |

### Woche 4 · Mo 04.01. – So 10.01. · Aufbau

| Wann | Wer | Was |
|---|---|---|
| Mo 04.01. | Adem | Zurück auf Montag bis Freitag. Gegner-Reel, sobald offiziell: „Mein Gegner: das weiß ich über ihn" (Muster des Comeback-Beitrags, 31 Shares). |
| Do 07.01. | Adem | Karussell 2 „Wie wird ein Boxkampf gewertet?" |
| Fr 08.01. | Berater | Zahlen-Check 3, Follower-Abgleich 2. |
| Sa 09.01. | Adem | **Göppingen-Tag:** Fahrt zur EWS Arena, Reel vor der Halle („Hier boxe ich in 4 Wochen"), Standort-Tag Göppingen, Göppinger Accounts markieren. Drehtag 4 dort. |

### Woche 5 · Mo 11.01. – So 17.01. · Tickets und Presse

| Wann | Wer | Was |
|---|---|---|
| Mo 11.01. | Adem | Presse-Mails raus (Sindelfinger Zeitung / Kreiszeitung Böblingen, NWZ Göppingen, SWR Sport BW). Text vom Berater, Fotos von Drehtag 4. |
| Do 14.01. | Adem | Ticket-Reel „So kommst du am 06.02. in die EWS Arena" + Story-Serie mit Link-Sticker; Link in Bio auf Tickets. |
| Fr 15.01. | Berater | Zahlen-Check 4. Erstes Zwischenfazit Wette 2: bringen Erklär-Reels und Karussells Saves (Ziel ≥ 5)? |
| Sa 16.01. | Adem | **Collab-Dreh** mit Gym oder Trainer (gemeinsamer Beitrag erscheint auf beiden Profilen). Drehtag 5. |

### Woche 6 · Mo 18.01. – So 24.01. · Letzte Aufbauwoche

| Wann | Wer | Was |
|---|---|---|
| Mo–Fr | Adem | Reels: Gewicht machen, Sparring-Tag, „Was kostet es, Profiboxer zu sein?", zweiter Collab-Beitrag, „Wer kommt am 06.02.? Kommentiert eure Stadt." |
| Do 21.01. | Adem | Karussell 3 „Warum 4 Runden und nicht 12?" |
| Fr 22.01. | Berater | Zahlen-Check 5, Follower-Abgleich 3, Göppingen-Zählung aus `demographics.json`. |
| Sa 23.01. | Adem | **Drehtag 6:** Fight-Week-Vorrat (Regeln, Handschuhe, Ablauf Kampfabend). |

### Woche 7 und 8 · Mo 25.01. – Sa 06.02. · Fight Week

| Wann | Wer | Was |
|---|---|---|
| Mo 25.01. – Fr 05.02. | Adem | Täglich ein Reel oder eine ausführliche Story-Strecke: Countdown, letzte Sparrings, Anreise, Kabine, Handschuhe. Broadcast-Kanal täglich eine Nachricht. |
| Fr 29.01. | Berater | Zahlen-Check 6. |
| Mi 03.02., 19 Uhr | Adem | **Live-Fragerunde**, 20 Minuten, vorher drei Tage in Stories ankündigen. |
| Do 04.02. | Adem | Karussell 4 „So läuft der Kampfabend": Einlass, Zeiten, Anfahrt, Tickets. |
| Fr 05.02. | Adem | Wiegen-Reel. |
| Sa 06.02. | Adem | Eine Story vor dem Einlauf, dann Handy weg. |

### Nachlauf · So 07.02. – Fr 12.02.

| Wann | Wer | Was |
|---|---|---|
| So 07.02. | Adem | Kampf in voller Länge (Debüt-Video hatte 34,6 s Wiedergabezeit, bester Wert des Accounts). |
| Mo 08.02. | Adem | Danke-Reel mit Team und Fans. Mi 10.02.: Karussell mit Fotos aus der Halle. |
| Fr 12.02. | Berater | Gesamtauswertung der acht Wochen gegen die Ziele aus Analyse 5.1, Vorschlag für den nächsten roten Faden. |

---

## 4. Der feste Wochenrhythmus (ab 14.12.)

| Tag | Adem | Berater | Zeit Adem |
|---|---|---|---|
| Montag | Reel posten, Kommentare, Stories | Fünf Skripte für den nächsten Drehtag liefern (Themen aus Kommentaren, Story-Antworten, Trainingsplan) | 30 min |
| Dienstag | Reel, Kommentare, Stories, abends Schnitt 2 Reels | | 1,5 h |
| Mittwoch | Reel, Kommentare, Stories | | 30 min |
| Donnerstag | Reel, Kommentare, Stories, alle 2 Wochen Karussell | Karussell-Texte | 30–75 min |
| Freitag | Reel, Kommentare, Stories, Datenexport anfordern | Zahlen-Check, Follower-Abgleich, Rückmeldung mit drei Sätzen: was lief, was nicht, was nächste Woche anders | 40 min |
| Samstag | Drehtag: 5 Talking-Heads + Trainingsbilder, Stories | | 2,5 h |
| Sonntag | Schnitt 3 Reels, Stories, Themenwünsche sammeln | | 2 h |
| **Summe** | | | **≈ 9,5 h** |

Rechnung: Dreh 2,5 h, Schnitt 5 × 35 min ≈ 3 h, Stories 7 × 8 min ≈ 1 h, Community 5 × 20 min ≈ 1,7 h,
Posten und Planen 1 h, Karussell im Schnitt 20 min pro Woche. Fällt der Drehtag aus, wird die Woche mit
drei Reels gefahren, nicht mit fünf schlechten.

---

## 5. Reel-Skripte für Woche 1 (Dreh Sa 12.12.)

Jedes Skript: Hook-Text (eingeblendet in Sekunde 0–1), gesprochener Text (20–35 Sekunden), Schlusssatz,
Caption. Bilder: Gesicht nah, Gym im Hintergrund, zwischendurch 2–3 Sekunden Trainingsbild.

**Reel 1 · Mo 14.12. · Säule „Weg nach Göppingen"**
- Hook-Text: *54 Tage bis zu meinem zweiten Profikampf.*
- Gesprochen: „Am 6. Februar boxe ich in der EWS Arena in Göppingen. Mein zweiter Profikampf, acht
  Wochen Vorbereitung. Ich nehme euch jeden Tag mit: Training um sechs, Vollzeitjob, abends wieder ins
  Gym. Und wer noch nie einen Boxkampf gesehen hat, bekommt hier erklärt, was im Ring passiert."
- Schluss: „Folg mir, dann verpasst du bis zum Kampfabend nichts."
- Caption: „54 Tage bis Göppingen. Am 06.02.2027 boxe ich in der EWS Arena, mein zweiter Profikampf. Ab
  heute nehme ich euch täglich mit: Profiboxer aus Sindelfingen, Vollzeitjob, Comeback nach acht Jahren.
  #boxen #profiboxen #göppingen #sindelfingen #böblingen"

**Reel 2 · Di 15.12. · Säule „Boxen erklärt"**
- Hook-Text: *Warum steht ein Boxer nie still?*
- Gesprochen: „Ein Kopf, der stillsteht, ist ein Ziel. Deshalb pendeln wir, auch wenn gerade kein Schlag
  kommt. Zweitens: Aus der Bewegung kommt mein Schlag schneller raus als aus dem Stand. Drittens: Wer
  sich bewegt, zwingt den anderen, jedes Mal neu zu zielen. Am 6. Februar: Schau auf meine Füße, nicht
  auf meine Fäuste."
- Schluss: „Speicher dir das für den Kampfabend."
- Caption: „Boxen erklärt, Teil 1: Warum ein Boxer nie stillsteht. Drei Gründe in 30 Sekunden, auch wenn
  du noch nie einen Kampf gesehen hast. #boxen #boxenerklärt #profiboxen #sindelfingen #göppingen"

**Reel 3 · Mi 16.12. · Säule „Mensch Adem"**
- Hook-Text: *„Hast du Angst, dass es wehtut?"*
- Gesprochen: „Das ist die Frage, die mir jeder stellt. Ehrliche Antwort: Der Schlag tut im Moment weniger
  weh, als man denkt, der Adrenalinspiegel ist zu hoch. Was wehtut, ist der Abend davor, wenn der Kopf
  anfängt zu rechnen. Dagegen hilft mir nur eins: Ich gehe den Kampf im Kopf durch, Runde für Runde, bis
  er langweilig wird."
- Schluss: „Schick das jemandem, der sich gerade vor etwas drückt."
- Caption: „Hast du Angst, dass es wehtut? Die ehrliche Antwort eines Profiboxers. #boxen #profiboxen
  #sindelfingen #böblingen"

**Reel 4 · Do 17.12. · Säule „Region und Team"**
- Hook-Text: *Ohne diese Leute kein Kampf in Göppingen.*
- Gesprochen: Kurze Vorstellung Gym, Trainer, Trainingspartner, je ein Satz, was die Person für die
  Vorbereitung bedeutet. Alle markieren. Zum Schluss: „Alles hier in Sindelfingen."
- Schluss: „Wer von euch trainiert auch hier in der Gegend? Kommentier dein Gym."
- Caption: „Mein Team für den 06.02. in Göppingen. Trainiert wird in Sindelfingen. #boxen #profiboxen
  #sindelfingen #böblingen #stuttgart"

**Reel 5 · Fr 18.12. · Säule „Weg nach Göppingen"**
- Hook-Text: *Woche 1 von 8: das lief, das nicht.*
- Gesprochen: Drei konkrete Zahlen der Woche (Kilometer, Runden Sparring, Gewicht auf der Waage), ein
  Fehler, eine Sache, die gut war.
- Schluss: „Was wollt ihr nächste Woche sehen? Schreibt es in die Kommentare, ich drehe es am Samstag."
- Caption: „Woche 1 von 8 bis Göppingen. Nächste Woche drehe ich, was ihr in den Kommentaren wollt.
  #boxen #profiboxen #göppingen #sindelfingen"

---

## 6. Karussell 1 (Do 17.12.): „3 Dinge, auf die du am 06.02. achten kannst"

Sechs Folien, Hochformat 4:5, pro Folie ein Satz groß, Foto oder Standbild dahinter:

1. **Cover:** Adems Gesicht, Text: „3 Dinge, auf die du am 06.02. im Ring achten kannst. Auch ohne
   Box-Ahnung."
2. **Die Füße.** „Wer sich mehr bewegt, bestimmt, wo gekämpft wird."
3. **Die Deckung.** „Hände oben heißt nicht Angst. Es heißt: Ich warte auf meinen Moment."
4. **Die Ecke.** „In der Minute Pause entscheidet der Trainer die nächste Runde. Schau in die Ecke, nicht
   auf die Anzeige."
5. **Bonus: die Wertung.** „Vier Runden, drei Punktrichter. Wer die Runde dominiert, bekommt 10 Punkte,
   der andere 9."
6. **Schluss:** „Speichern und am 06.02. in der EWS Arena Göppingen mitreden. Tickets: Link in der Bio."

Caption: „Boxen erklärt zum Mitnehmen: drei Dinge, an denen du am Kampfabend erkennst, wer die Runde
gewinnt. Speicher dir den Beitrag für den 06.02. #boxen #boxenerklärt #göppingen #sindelfingen"
