# Shift Happens · IT-Tage 2026

Browserbasierter Vortragsdraft im DEVK-Stil für Dr. Lofi Dewanto und Patrick van Issem.
**Draft 0.7 · Stand 24.11.2026 · nicht extern freigegeben.**

Für die Wiederaufnahme und Auslagerung des Ordners zuerst [`PLAN.MD`](PLAN.MD)
lesen: dort stehen Auftrag, Entscheidungen, Quellenkontext und eigenständige Startbefehle.

## Ansehen

[`index.html`](index.html) direkt im Browser öffnen. Keine Installation, kein CDN,
kein Login und kein Internet für den Foliensatz erforderlich.

Alternativ aus diesem Präsentationsordner:

```bash
python3 -m http.server 8765 --bind 127.0.0.1 --directory .
```

Dann **http://localhost:8765** aufrufen. Der lokale Server stellt auch die
Review-Dateien bereit: nur an Loopback binden, nicht öffentlich betreiben.

### Bedienung

| Funktion | Bedienung |
|---|---|
| Nächste / vorherige Folie | Pfeiltasten, Bild auf/ab oder Buttons |
| Erste / letzte Folie | Pos1 / Ende |
| Weihnachtsmusik auf der Titelfolie an/aus | M (startet nach dem ersten Klick oder Tastendruck; „Jingle Bells“, gemeinfrei, im Browser erzeugt) |
| Sprechernotizen | `N` oder „Notizen“; `Esc` schließt |
| Übersicht | `O` oder „Übersicht“ |
| Vollbild | `F` oder „Vollbild“, sofern vom Browser unterstützt; Steuerung unten bei Mauszeiger oder Tastaturfokus |
| Zwei Bildschirme | „Präsentieren“ öffnet die synchronisierte Sprecheransicht in einem zweiten Fenster |
| Direktlink | URL mit Folien-ID, z. B. `index.html#kisssdd-prozess` |
| Mobil | Horizontal wischen oder Buttons; 16:9 wird passend skaliert |
| PDF | „PDF / Druck“ oder Browser-Druckfunktion |

PDF-Druck: Hintergrundgrafiken aktivieren, Kopf-/Fußzeilen deaktivieren,
keine Ränder. Das CSS gibt ein 16:9-Seitenformat vor. Gedruckt werden **alle
27 Folien**, ohne Sprechernotizen.
Das tatsächliche Druckergebnis muss im Zielbrowser geprüft werden.

### Präsentieren mit zwei Bildschirmen

1. Das Deck auf dem Publikumsbildschirm öffnen und **„Präsentieren“** klicken.
   Wenn kein Fenster aufgeht, Pop-ups für die Seite erlauben und erneut klicken.
2. Das neue Fenster auf den Sprechermonitor ziehen. Es zeigt die aktuelle Folie,
   Notizen mit hervorgehobenen Sprecherwechseln und eine Miniatur der nächsten Folie.
   Das ursprüngliche Fenster zeigt nur die aktuelle Folie. Dort bei
   Bedarf ins Fenster klicken und mit `F` ins Vollbild wechseln.
3. Mit den Pfeiltasten in beiden Fenstern oder mit den Buttons im Sprecherfenster
   weiterblättern. Beide Ansichten bleiben synchron.
4. Im Sprecherfenster **„Präsentation beenden“** klicken oder es schließen.
   Alternativ im Publikumsfenster nach Verlassen des Vollbilds `Esc` drücken.

**Die Sprecheransicht ist kein Zugriffsschutz:** Die Notizen sind weiterhin Teil
des HTML und für alle lesbar, die das Deck öffnen können. Interne Quellenlinks
liegen nur in `SOURCES.md`, nicht im Hosting-Paket. Auch Notizen vor Veröffentlichung reviewen.

## Inhalt und Timing

**27 Folien ohne Backups.** Vorläufiger 45-Minuten-Slot:
40 Minuten verteiltes Timing, davon zwei Minuten Vorstellung, zehn Minuten Enablement,
zwei Minuten Ausblick, fünf Minuten Fragen und eine Minute Abschluss. Fünf Minuten Puffer.
Slotdauer noch bestätigen.

Der rote Faden:

1. Was Developer Relations ist, warum Cloud-Enablement dazugehört und wo das DEVK-Team in der Plattform sitzt
2. Needs verstehen: Developer Journey, Arbeitsumgebung, Wissen und Prozesse
3. Die Reise: Cloud-Auftrag im Januar, KI-Schwerpunkt ab Februar, parallele Cloud-Needs und Toolarbeit im Juli
4. Warum devkcode entstand; OpenCode als Basis und devkcode als Ausführungsrahmen
5. Enablement: Vibe Coding und Specification-Driven Development im Vergleich, mit KissSDD als Beispiel
6. Ausblick: Technologie, Organisation, Umfeld und ein mögliches IDE-Zielbild

Keine behaupteten Produktivitätsprozente, realisierten Budgeteinsparungen oder
abgeschlossenen Migrationen. Zukunft, Konzept und Prototyp sind gekennzeichnet.

Die Ergänzung vom 12.11. nutzt eine aufbereitete interne Zeitleiste bis 11.11.
für ausgewählte Meilensteine, nicht als vollständige Jahreschronik oder aktuellen
Produkt-/Freigabenachweis. Teamwachstum, devkcode-Entstehung und Lehren zu Wartbarkeit
und Feedback sind ergänzt; für den Kickoff-Ausblick gilt der neuere Workshopstand
unten. Die Workshop-Primärquelle wurde am 12.11. erneut
geprüft: weiterhin acht datierte durchgeführte Termine. Quellen und Aussagegrenzen
stehen in `SOURCES.md`; personenbezogene Chat-Auswertungen sind nicht im Deck.

Am 19.11. wurden Auftrag, Bedarfsanalyse, Einstiegshilfen und Developer Journey
anhand der Vorstandspräsentation vom Juli geschärft. Cloud-Begleitung und
Wissensaustausch sind die zwei Leitmotive; der „Golden Path“ ist ein Zielbild,
kein Nachweis eines ausgerollten Standards. Kickoff-Ergebnisse wurden dabei
nicht recherchiert oder vorweggenommen.

Am 24.11. wurde der Kickoff-Ergebnisentwurf vom 19.11. ausgewertet. Der Auftrag
beschreibt nun ausdrücklich die praktische Mitarbeit ohne Übernahme der Verantwortung
des Produktteams. Der Ausblick stellt die offenen Fragen zu fertigen Alternativen
und der langfristigen Verantwortung für devkcode. Das IDE-Bild illustriert ein Zielbild,
keine Produktankündigung. Es zeigt interne Details und ist vor externer Verwendung zu prüfen.
Ein fester Pilotstart im Januar oder neue Teamstandards
werden nicht behauptet.

## Bearbeiten

- `slides/*.md`: **eine editierbare Markdown-Datei pro Folie**, inklusive Notizen.
- `deck.json`: übergreifende Deck-Metadaten.
- `deck.css`: Gestaltung, Hausschriften, Layouts und Druckansicht.
- `deck.js`: Navigation, Übersicht, Notizen, Touch, Vollbild und Synchronisierung der Sprecheransicht.
- `slide_source.py`: liest und validiert das Folienformat.
- `build.py`: generiert das fertige `index.html`, nur Python-Standardbibliothek.
- `qr.py`: kleiner QR-Code-Encoder (Byte-Modus, Level M) für die LinkedIn-Codes auf der Abschlussfolie, ebenfalls nur Standardbibliothek.

```bash
python3 -B build.py
python3 -B test_deck.py
```

Nach Änderungen an den Markdown-Dateien das HTML mit diesen Befehlen neu erstellen
und prüfen. **`index.html` nicht direkt bearbeiten**: Änderungen darin werden beim
nächsten Build überschrieben. `slides.json` wurde vollständig durch die einzelnen
Folien ersetzt; es gibt keine zweite Inhaltsquelle.

### Eine Folie bearbeiten

Beispiel: [`slides/02-die-eigentliche-frage.md`](slides/02-die-eigentliche-frage.md).

```markdown
---
id: die-eigentliche-frage
chapter: Auftakt
layout: statement
minutes: 1
sources: [S01, S02, S03]
---

# Was braucht ein Produktteam
für den Einstieg in die Cloud?

Wie richte ich meine Arbeitsumgebung ein? Welche Zugänge brauche ich? Wer hilft mir beim ersten Deployment?

## Kernaussage

Mit diesen Fragen sind wir zu den Produktteams gegangen.

## Sprechernotizen

Hier stehen Hinweise für den Vortrag.
```

- `#` beginnt den Titel. Direkt folgende Zeilen gehören bis zur ersten Leerzeile
  zum Titel und erzeugen sichtbare Zeilenumbrüche.
- Der Text zwischen Titel und erstem `##`-Abschnitt ist die optionale Einleitung.
- `## Kernaussage` ist optional; wenn der Abschnitt fehlt oder leer ist, erscheint kein Hinweisblock auf der Folie. `## Sprechernotizen` bleibt Pflicht.
- In den Notizen `Sprecher: …` und, wenn die nächste Folie jemand anderes übernimmt,
  `Übergabe an …: …` je als eigenen Absatz schreiben. Beide Zeilen werden in der Notizansicht hervorgehoben.
- Die Kopfzeilen sind ein bewusst kleines **YAML-kompatibles Metadatenformat**,
  kein allgemeiner YAML-Parser: eine Zeile pro Feld, keine verschachtelten Werte,
  Kommentare, YAML-Aliase oder mehrzeiligen YAML-Blöcke. Textwerte können unquotiert,
  mit JSON-Doppelanführungszeichen oder einfachen YAML-Anführungszeichen stehen.
- `minutes` ist eine nichtnegative ganze Zahl, `sources` eine Liste von IDs aus
  `SOURCES.md`. Für Backup-Folien zusätzlich `backup: true` setzen.
- Unterstützt wird **strukturelles Markdown** mit den hier beschriebenen
  Überschriften, Karten und Codeblöcken. Fließtext ist Klartext: `**fett**`, Listen,
  Inline-Links und HTML werden nicht als zusätzliche Formatierung interpretiert.
  Zeilenumbrüche in Titel, Einleitung und Kartentext sind bewusst gesetzt;
  beim Bearbeiten besser den automatischen Zeilenumbruch des Editors nutzen.
- Notizen sind weiterhin Teil des fertigen HTML, kein privater Presenter-Bereich.

### Karten, Links und Spezialfolien

Für `cards`, `split`, `journey` und die anderen Kartenlayouts:

```markdown
## Karten

### Erste Karte
> number: 01

Text der ersten Karte.

### Zweite Karte
> url: https://example.com/

Anzeigetext des Links
```

`number` und `url` sind optional und stehen direkt unter dem Kartentitel;
Links müssen absolute HTTP(S)-URLs oder einfache `mailto:`-Links sein. In `closing`
kann eine Karte mit `> portrait: portraits/name.png` ein lokales Porträt zeigen.
Mit `> linkedin: https://www.linkedin.com/in/profil/` zeigt eine `closing`-Karte
zusätzlich den Profil-Link und einen beim Build erzeugten QR-Code.
Verfügbare Layouts:
`hero`, `statement`, `cards`, `timeline`, `split`, `journey`, `pairs`,
`platform`, `architecture`, `demo`, `terminal`, `evidence`, `closing`, `speaker`, `alarm`, `picture`, `comparison`.
`comparison` erwartet statt `## Karten` einen Abschnitt `## Tabelle` mit einer Markdown-Tabelle
(Kopfzeile = Optionen, erste Spalte = Kriterien); `> auswahl: Spaltenname` hebt die gewählte Option hervor.
Die bestehenden Dateien dienen als Beispiele für passende Kartenzahlen.

- Deckblatt: `layout: hero` verwendet die nachgezeichnete IT-Tage-Grafik aus
  `pictures/it-tage-2026-cover.svg`. Sichtbar sind die Namen aus den Kartentiteln,
  der Folientitel und die Einleitung als Untertitel; die Sprechernotizen bleiben erhalten.
- Terminaltext: `## Code`, darunter genau ein eingezäunter `text`-Codeblock.
- Plattformdiagramm: `layout: platform` und `## Diagramm` mit genau einem
  `json`-Codeblock; siehe [`slides/05-plattform-kontext.md`](slides/05-plattform-kontext.md).
  Karten und zusätzlicher Terminaltext sind auf dieser Spezialfolie nicht vorgesehen.
- Vorstellung: `layout: speaker` und optional `portrait: portraits/name.png` in
  den Metadaten. Ohne Bilddatei zeigt die Folie „Foto folgt“. Neue Porträts auch
  in die Pages-Whitelist und die Tests aufnehmen.
- Bildfolie: `layout: picture`, `picture: pictures/name.svg` (oder JPG, PNG, WebP)
  und ein beschreibender `picture-alt`. Neue Bilddateien auch in die Pages-Whitelist
  und die Tests aufnehmen.

### Reihenfolge und neue Folien

Die **Nummer am Anfang des Dateinamens** bestimmt die Reihenfolge, bei gleicher
Nummer entscheidet der Dateiname alphabetisch. Dateien umbenennen, um Folien
umzusortieren; die `id` dabei unverändert lassen, damit Direktlinks stabil bleiben.
Jede ID muss eindeutig sein. Alle `.md`-Dateien direkt in `slides/` werden eingelesen.
Alternative Fassungen in `slides/drafts/` werden beim Build nicht berücksichtigt.

Für eine neue Folie [`SLIDE_TEMPLATE.md`](SLIDE_TEMPLATE.md) nach beispielsweise
`slides/27-neue-folie.md` kopieren. ID, Kapitel, Quellen, Layout und Timing anpassen,
danach bauen und testen. Die bestehenden Timingtests erwarten 40 Minuten
und zehn Minuten Enablement; bei bewusst geändertem Zeitplan Tests und Dokumentation
mit aktualisieren. Der Build meldet Formatfehler mit dem betreffenden Dateinamen.

Unterschiedliche Layouttypen sind bewusst knapp gehalten; längere Texte besser
in Notizen verschieben als die Folien zu überladen. Das Browserdeck benötigt
`index.html`, `deck.css`, `deck.js` und die eingebundenen lokalen Porträts,
nicht die Markdown-Quellen.

## DEVK-Gestaltung

Logo-SVG und Farbwerte stammen aus der neueren internen KI-Community-Vorlage:
DEVK-Grün `#008746`, Dunkelgrün `#005437`, Hellgrün `#8bc379`, Gelb `#fdc75f`
und ergänzend Petrol. Ahkio für Überschriften und Univers Next Pro für Text
werden ausschließlich über lokal installierte Fonts verwendet.

**Ohne Hausschriften greifen System-Fallbacks.** Keine Fontdateien wurden kopiert
oder veröffentlicht. Für finale CI-Konformität Fonts, Logo-Verwendung und Layout
mit dem DEVK-Markenteam prüfen; der Draft ist keine abgenommene Corporate-Vorlage.

## GitLab Pages · geschützte Vorschau

Das vollständige Arbeitsprojekt liegt in GitLab unter
[devrel/presentations/it-tage-2026](https://git.hv.devk.de/devrel/presentations/it-tage-2026).
Untergruppe und Projekt sind **intern** sichtbar, nicht nur für das DevRel-Team.
Die Dateien liegen direkt im Repository-Root; interne Quellen- und Review-Dateien
sind bewusst Teil dieses internen Repositories. `IDP DEVK.png` ist die Originalgrafik
der Plattform-Kontextfolie und keine Laufzeitabhängigkeit des Decks.

Die aktive [`.gitlab-ci.yml`](.gitlab-ci.yml) baut und testet das Deck bei Änderungen
auf dem Default-Branch `main` und veröffentlicht anschließend automatisch
**ausschließlich `index.html`, `deck.css`, `deck.js` und die explizit benannten
Porträts und Folienbilder** über GitLab Pages.
Schlägt Build oder Test fehl, wird kein neues Pages-Artefakt bereitgestellt.
Die optionalen JavaScript-Tests bleiben im schlanken Python-Image übersprungen.
[`gitlab-pages.example.yml`](gitlab-pages.example.yml) ist nur noch eine Referenzkopie.

**Pages-Zugriff: nur berechtigte Projektmitglieder nach GitLab-Anmeldung**
(`pages_access_level=private`), nicht öffentlich. Die Pages-Adresse erscheint nach
erfolgreicher Bereitstellung im Projekt unter **Deploy → Pages**. Die interne
Repository-Sichtbarkeit und die strengere Pages-Zugriffsregel sind getrennte
Einstellungen. CI-Artefakt-Downloads sind zusätzlich auf Developer und höhere
Projektrollen beschränkt.

Quellenverzeichnis, Markdown-Folien, Review-Dateien und Originalgrafik werden nicht
auf Pages veröffentlicht. **Sprechernotizen stehen dagegen im HTML und sind für
Pages-Berechtigte lesbar.** Das geschützte Hosting ist keine externe Inhaltsfreigabe;
eine öffentliche Freischaltung bleibt ein gesonderter Auftrag nach Inhaltsreview.
`noindex` ist lediglich ein Suchmaschinenhinweis, kein Zugriffsschutz.

## Prüfung und offene Punkte

Siehe [`REVIEW.md`](REVIEW.md), [`SOURCES.md`](SOURCES.md) und [`DEMO.md`](DEMO.md).
Struktur- und JavaScript-Logiktests ersetzen keine visuelle Browserprüfung.
Vor dem Vortrag insbesondere Layout mit den tatsächlichen Hausschriften,
Beamerauflösung, Vollbild und PDF-Ausgabe überprüfen.

KI-unterstützt erstellt mit devkcode/opencode; fachliche und externe Freigabe ausstehend.
