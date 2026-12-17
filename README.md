# Stimmklon

**Text zu Sprache mit geklonter Stimme – offline auf dem eigenen Windows-PC.**

Stimmklon wandelt eingegebenen Text in eine Audiodatei um, gesprochen in der Stimme einer kurzen Referenzaufnahme (10–30 Sekunden). Alles läuft lokal, ohne Cloud-Dienst und ohne laufende Kosten. Eine Grafikkarte ist nicht nötig.

Entwickelt von **Anton Pfaller**.

---

## Funktionen

- Einfaches Fenster: Text eingeben, auf „Audio erzeugen“ klicken, fertig
- Stimme aus einer beliebigen WAV-Referenzaufnahme
- Deutsche Sprachausgabe (Modell: [Chatterbox Multilingual](https://github.com/resemble-ai/chatterbox) von Resemble AI)
- Lange Texte werden automatisch in Sätze aufgeteilt und wieder zusammengefügt
- Regler für Ausdruck/Emotion und Nähe zur Referenzstimme
- Ausgabe als WAV-Datei mit Datum und Uhrzeit im Dateinamen

## Dateien

| Datei | Zweck |
|---|---|
| `1_einrichten.bat` | Einmalige Einrichtung: legt eine eigene Python-Umgebung (`venv`) an und installiert alle Pakete |
| `2_starten.bat` | Startet das Programm |
| `stimmklon.py` | Das eigentliche Programm mit Oberfläche |

## Voraussetzungen

- Windows 10 oder 11
- **Python 3.11** (andere Versionen können wegen der Paketabhängigkeiten Probleme machen)
- ca. **5–6 GB** freier Speicherplatz (Pakete + Sprachmodell)
- **16 GB RAM** empfohlen (das Modell belegt im Betrieb etwa 4–6 GB)
- Internetverbindung nur für die Einrichtung und den ersten Start

## Installation

1. Python 3.11 installieren, z. B. in der Eingabeaufforderung:
   ```
   winget install Python.Python.3.11
   ```
2. Dieses Repository herunterladen (Code → Download ZIP) und entpacken.
3. Im Programmordner einen Unterordner `stimme` anlegen und die Referenzaufnahme als `referenz.wav` hineinlegen (siehe unten).
4. `1_einrichten.bat` per Doppelklick ausführen. Dauert einige Minuten (ca. 1–2 GB Download).
5. `2_starten.bat` ausführen. Beim **ersten Start** wird das Sprachmodell (ca. 3 GB) heruntergeladen.

### Was bei der Einrichtung passiert

`1_einrichten.bat` lädt **nur Python-Bibliotheken** herunter, noch keine Stimme und kein Modell. Dazu gehören u. a. PyTorch (Rechen-Engine für neuronale Netze), Chatterbox (das Sprachprogramm) sowie Bibliotheken für Audio, Zahlen und Texte. Mit allen Abhängigkeiten sind das rund 100 Pakete. Sie landen ausschließlich im Unterordner `venv` und verändern das restliche System nicht.

Das eigentliche Sprachmodell (die „gelernten“ Gewichte, ca. 3 GB) wird erst beim **ersten Start** über `2_starten.bat` geladen und danach im Cache wiederverwendet.

### Wie die Stimme entsteht

Das Modell wird **nicht trainiert** oder „angelernt“. Es ist ein allgemeines Sprachmodell, das bei jedem Durchlauf eine kurze Referenzaufnahme anhört und deren Klang nachahmt. Für eine neue Stimme genügt deshalb eine neue Audiodatei, ohne weiteren Download und ohne Wartezeit. Als Referenz am besten eine **echte WAV-Datei** verwenden (siehe Tipps unten).

## Benutzung

1. `2_starten.bat` starten und warten, bis unten im Fenster **„Bereit“** steht (ca. 1 Minute).
2. Text eingeben und auf **„Audio erzeugen“** klicken.
3. Die fertige Datei öffnet sich automatisch und liegt im Ordner `ausgabe`.

Über **„Andere Referenzstimme…“** lässt sich jederzeit eine andere Stimme auswählen.
Das Programm kann offen bleiben, für weitere Texte wird das Modell nicht neu geladen.

**Rechenzeit:** Auf einem aktuellen Notebook-Prozessor ohne Grafikkarte ca. 30–60 Sekunden für 200 Zeichen Text.

## Tipps für eine gute Referenzaufnahme

- **Echte WAV-Datei** verwenden. Eine nur umbenannte `.m4a` funktioniert nicht.
- 10–30 Sekunden ruhige, gleichmäßige Sprache, ohne Musik oder Hintergrundgeräusche
- Direkt mit Sprache beginnen, keine lange Stille oder Klicks am Anfang
  (das Modell nutzt vor allem die ersten 6–10 Sekunden)
- Möglichst unkomprimiert aufnehmen, z. B. mit einer Recorder-App im WAV-Format oder mit Audacity

## Tipps für die Ausgabe

- Klingt es gehetzt: Regler **„Nähe zur Referenz (cfg)“** auf ca. 0,3 senken
- **„Ausdruck“** zwischen 0,4 und 0,5 wirkt meist am natürlichsten
- Kommas und Punkte setzen, wo Pausen entstehen sollen
- Zahlen und Abkürzungen ausschreiben („zwanzig Euro“ statt „20 €“)

## Speicherorte und Deinstallation

| Was | Wo |
|---|---|
| Programm und Python-Pakete | Programmordner (inkl. `venv`) |
| Sprachmodell (ca. 3 GB) | `C:\Users\<Name>\.cache\huggingface` |
| Sprachdaten einer Abhängigkeit | `C:\Users\<Name>\.pkuseg` |
| Download-Zwischenspeicher von pip | `C:\Users\<Name>\AppData\Local\pip\Cache` |

Zum vollständigen Entfernen diese Ordner löschen und Python 3.11 bei Bedarf unter *Einstellungen → Apps* deinstallieren.

## Hinweise

- Die Meldungen „FutureWarning“, „UserWarning“ und „HF_TOKEN“ im schwarzen Fenster sind harmlos.
- Chatterbox versieht jede erzeugte Datei mit einem unhörbaren Wasserzeichen (Resemble Perth).
- **Stimmen echter Personen nur mit deren Einverständnis klonen.**

## Danksagung

Sprachmodell: [Chatterbox](https://github.com/resemble-ai/chatterbox) von Resemble AI (MIT-Lizenz).
