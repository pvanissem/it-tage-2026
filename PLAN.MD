# Projektkontext und Arbeitsplan · IT-Tage 2026

**Bei Wiederaufnahme zuerst diese Datei lesen**, danach `README.md`, `REVIEW.md`,
`SOURCES.md` und bei Demo-Arbeit `DEMO.md`.

Stand: **24.11.2026 · Draft 0.7**. Dieses Dokument sichert den Kontext für eine
Auslagerung des gesamten Ordners in ein eigenständiges Projekt. Es ist eine
interne Arbeitsdatei und gehört **nicht** in das öffentliche Hosting-Paket.

## 1. Auftrag und gewünschtes Ergebnis

Patrick van Issem möchte einen ersten Foliensatz für den Vortrag mit Dr. Lofi
Dewanto bei den **IT-Tagen 2026 in Frankfurt im Dezember** erstellen.
Ausgangspunkt ist die eingereichte Session:

**„Shift Happens: DevRel als Treiber der KI-Transformation in der Softwareentwicklung“**

Einreichung:
https://confluence.hv.devk.de/spaces/DEVREL/pages/400395415/IT+Tage+2026+Dezember

Recherchequellen:

- GitLab-Gruppe: https://git.hv.devk.de/devrel
- Confluence-Space DEVREL:
  https://confluence.hv.devk.de/spaces/DEVREL/pages/392433709/DevRel

Der Nutzer hat den zunächst vorgesehenen PowerPoint-Entwurf auf einen
**Online-Foliensatz** umgesteuert. Maßgeblich ist daher ein browserbasiertes Deck
im DEVK-Stil, lokal nutzbar und später statisch hostbar, nicht eine PPTX-Datei.

### Inhaltliche Schwerpunkte aus dem Nutzerbriefing

1. **devkcode:** Einsatz und Entwicklung für ein begrenztes, sicherheitsbewusstes
   Arbeiten mit KI-Agenten in der Softwareentwicklung.
2. **Cloud-Migration:** Needs der Teams analysieren, Hürden verstehen und
   passendes Enablement statt einer pauschalen Schulungs- oder Toolkampagne anbieten.
3. **Team im Aufbau:** erstes Halbjahr quasi nur eine Person; erst seit November
   vollzählig mit vier Mitgliedern. Diese Angaben stammen vom Nutzer, nicht aus
   einer vollständigen Personal-/FTE-Historie.

Die Präsentation soll erklären, was aufgebaut und gelernt wurde. Sie ist **kein
abgeschlossener Transformations- oder ROI-Bericht** und keine Bewertung einzelner
Mitarbeitender oder Teams.

## 2. Einreichung und Dramaturgie

Der Abstract beschreibt eine Reise: Das DevRel-Team wurde gegründet, um Entwickler
auf dem Weg in die Cloud zu begleiten. KI traf das Team mitten in dieser Reise,
veränderte nicht die Mission, sondern eröffnete eine zusätzliche Form des
Enablements. Der Vortrag zeigt den Startpunkt, konkrete Hilfen und bisherige Lehren.

Die drei eingereichten Lernziele:

- KI-Agenten und die Rolle von OpenCode verstehen.
- Konkrete Unterstützung für Entwickleralltag und Developer Journey einordnen.
- Eine Developer Journey anhand einer Live-Demo mit OpenCode als Agentenbasis erleben.

Die Demo wird mit **devkcode** durchgeführt. OpenCode wird darin als zugrunde
liegende Agentenbasis erklärt, nicht als eigene DEVK-Entwicklung ausgegeben.

### Gewählter roter Faden

**Cloud-Aufhänger → DevRel-Begriff → Teamaufbau → Needs verstehen → Einstiegshilfen → KI als Shift
→ OpenCode/devkcode → Leitplanken → Developer Journey → Demo → Belege und Lehren
→ nächster Abschnitt.**

Keine reine Jahreschronik und keine Aneinanderreihung isolierter Tool-Demos.
Das Teamwachstum erklärt die Priorisierung auf wiederverwendbare Hilfen.

### Speaker

- Dr. Lofi Dewanto: Leiter Gruppe Verkaufsanwendungen · Competence Center Java.
- Patrick van Issem: Fachgebietsleiter · Plattformteam DevRel (Nutzerkorrektur
  auf der Titelfolie bei der Wiederaufnahme).

Rollen vor der Konferenz bestätigen. Lofi ist Speaker und begleitender Berater;
nicht automatisch als eines der vier DevRel-Teammitglieder mitzählen.
Vorgeschlagene Übergaben stehen in den Sprechernotizen, sind noch nicht abgestimmt.

## 3. Aktueller Lieferstand

Vorhanden ist ein vollständiger erster **HTML/CSS/JavaScript-Draft**:

- **30 Folien: 27 Hauptfolien und drei Backups.** Je eine Vorstellung direkt nach dem Titel.
- 16:9-Layout auf einer internen 1600×900-Fläche, passend zum Viewport skaliert.
- Pfeiltasten, Buttons, Folienübersicht, stabile Hash-Direktlinks und Touch-Navigation.
- Sprechernotizen pro Folie und Vollbildfunktion, sofern vom Browser unterstützt.
- Druck-CSS für PDF-Ausgabe aller 30 Folien ohne Notizen.
- Statische lokale Assets, keine CDN-/Framework-/Netzwerkabhängigkeit zur Laufzeit.
- Quellenzuordnung, Freigabecheckliste und vorgeschlagenes Demo-Drehbuch.
- Aktive GitLab-Pages-Pipeline mit Build, Tests und Laufzeitdatei-Whitelist;
  Pages-Zugriff auf Projektmitglieder begrenzt, keine öffentliche Freischaltung.

### Timing-Annahme

Vorläufig **45 Minuten einschließlich Demo und Fragen**:
43 Minuten in den Folien verteilt, davon zwei Minuten Vorstellung, acht Minuten
Live-Demo und fünf Minuten Fragen; zwei Minuten Puffer. Die Einreichung nennt keine
bestätigte Slotdauer.
Bei Änderung des Timings die entsprechenden festen Erwartungen in `test_deck.py`
und Angaben in `README.md` ebenfalls aktualisieren.

### Was noch nicht vorliegt

- Keine tatsächliche Demo-Durchführung oder Aufzeichnung.
- Keine visuelle Abnahme im echten Browser, mit Beamer oder mit DEVK-Hausschriften.
- Keine überprüfte PDF-Ausgabe oder verifiziertes Fullscreen-Verhalten im Zielbrowser.
- Keine abschließende fachliche, Security-/Governance- oder externe Markenfreigabe.
- Kein öffentlicher Projektlink, QR-Code oder extern erreichbares Hosting.
- Ursprünglicher Lieferstand ohne GitLab-Anlage; interner Repository-Auftrag
  und separater Auftrag für geschützte Pages-Vorschau siehe Ergänzungen unten.

## 4. Recherche und Beleggrenzen

Bei der Erstrecherche am 06.11. wurde das Inventar der **83 Confluence-Seiten im DEVREL-Space** abgerufen,
ebenso die **27 gruppeneigenen GitLab-Projekte einschließlich Untergruppen**.
Die Seiteninhalte wurden gelesen beziehungsweise für die Recherche abgerufen;
die für die Story relevanten Quellen sind in `SOURCES.md` ausgewertet und verlinkt.
Nicht jedes Projekt wurde vollständig im Code untersucht. Ein neues
DevRel-Archiv-Repository lieferte einen leeren Repository-Tree.

Gezielte Ergänzung am 12.11.: Nutzerseite 471876813 (v2, 11.11.) und ihre vier
Unterseiten 471876814–817 (je v1, 11.11.) gelesen; Workshop-Übersicht und originale
Kickoff-Themenseite erneut geprüft. Keine erneute Gesamtinventur und keine Prüfung
des zugrunde liegenden Rohchats. Neue Quellen-IDs S19–S22 sichern die Aussagegrenzen.

`SOURCES.md` ist die dauerhafte Zuordnung der Quellen-IDs aus `slides/*.md`.
Temporäre Recherchekopien und die Testumgebung der ursprünglichen Sitzung sind
**keine Projektabhängigkeit** und müssen nicht mit umziehen.

### Wichtige Befunde

- Die Needs betreffen Arbeitsumgebung, Systemzugriff/Testbarkeit, Wissen,
  Plattformkonventionen, Prozesse und zusätzliche Betriebsverantwortung.
  Nicht jede Hürde ist ein Skill-Gap und nicht jede ist durch KI lösbar.
- Die dokumentierte Gesprächsmethodik ist **Enabler statt Audit**: freiwillig,
  vertraulich, aggregiert und mit Rückspiegelung vor Weiterverwendung.
- Die Workshop-Übersicht v48 vom 09.11., erneut gelesen 12.11., belegt **acht Termine mit Datum und
  explizitem Durchführungsstatus**: 05.03., 01.04., 14.04., 28.04., 22.05.,
  26.05., 22.06. und 23.09.2026. Undatierte Einträge nicht zählen. Das sind keine
  Teilnehmerzahlen und nicht automatisch acht unterschiedliche Teams. Termin 12.11.
  ist in der Quelle noch geplant und wird nicht gezählt.
- devkcode stellt eine gepinnte OpenCode-Auslieferung und eine containerlose
  nono-Prozess-Sandbox bereit: Landlock unter Linux, Seatbelt unter macOS.
- Bei GitLab-HTTP-Proxy-Routen verbleiben echte Tokens auf dem Host; der Agent
  sieht einen Sitzungstoken. Das gilt **nicht** pauschal für Environment-Credentials.
- Git-Hooks und Tool-Guards unterstützen die KI-Kennzeichnung und verhindern
  erkennbare versehentliche Verstöße. Sie sind **keine lückenlose Security-Grenze**.
- Der Juli-Richtlinienentwurf dokumentiert Governance-Anforderungen und einen
  damaligen Prüfstand. Er ist weder eine finale Richtlinie noch eine vollständige
  aktuelle technische Prüfung. Das aktuelle README belegt keine vollständige
  organisatorische Freigabe.
- DEVK Dev Buddy ist eine separate read-only Webanwendung mit AWS-/Onboarding-
  Personas, nicht devkcode. Java-MCP ist im verwendeten Quellenstand ein Prototyp;
  Community-Formate sind ein Konzept. Diese Reifegrade nicht vermischen.
- Am 24.11. wurde der Entwurf der **Kickoff-Ergebnisse vom 19.11.** gelesen (S24).
  Auftrag: praktisch mitarbeiten, ohne die Verantwortung des Produktteams zu übernehmen.
  Erste Cloud-Begleitung in Vorbereitung, Planning Day als Experiment; konkrete
  Quartalsziele, langfristige devkcode-Verantwortung und Kennzahlen bleiben offen.

### Nicht erfinden oder extern übernehmen

Keine realisierten Budgeteinsparungen, organisationsweiten Produktivitätsprozente,
abgeschlossenen Cloud-Migrationen oder pauschalen „vollständig sicher/compliant“-
Behauptungen. Keine Namen, direkten Interviewzitate, sensiblen Teamkritiken,
internen Architekturgrößen, Secrets oder Produktionsdaten auf Konferenzfolien.
Java-MCP-Benchmarkwerte nicht auf andere Aufgaben generalisieren.

## 5. Design und technische Entscheidungen

Die neuere **KI-Community-Vorlage** wurde der älteren blau gestalteten
Vorstandspräsentation vorgezogen. Die Vorlage dokumentiert DEVK-Corporate-Farben,
Logo-SVG und Hausschriften; genaue Referenz und Quellstand stehen unter S18 in
`SOURCES.md`.

- Primärfarben: Grün `#008746`, Dunkelgrün `#005437`, Hellgrün `#8bc379`.
- Akzente: Gelb `#fdc75f`, Petrol `#4ebaaf`, dezente helle Flächen.
- Headlines: lokal installiertes **Ahkio**; Text: **Univers Next Pro**.
- Ohne Hausschriften werden System-Fallbacks genutzt. Keine lizenzpflichtigen
  Fontdateien wurden kopiert oder verteilt.
- Logo als eingebettetes SVG aus der internen Vorlage; Nutzung noch abnehmen lassen.
- Klare Kernaussagen auf den Folien, Erklärungen und Beleggrenzen in den Notizen.
- `slides/*.md` sind die editierbaren Inhaltsquellen, eine Datei pro Folie.
  `deck.json` enthält Deck-Metadaten. `index.html` wird daraus erzeugt.
- Python-Standardbibliothek für die Generierung; kein npm-Projekt erforderlich.
- Kein Backend, Tracking, Local Storage oder automatische externe API-Anbindung.

**Sprechernotizen sind kein geschützter Privatbereich.** Sie stehen im HTML und
wären nach Veröffentlichung öffentlich lesbar. Auch sie benötigen Externfreigabe.
`noindex,nofollow` ist nur ein Suchmaschinenhinweis und kein Zugriffsschutz.

## 6. Dateien und unabhängige Weiterarbeit

| Datei | Rolle |
|---|---|
| `PLAN.MD` | Auftrag, Entscheidungen, Status und Wiederaufnahme-Kontext |
| `README.md` | Bedienung, Technik und Nutzung |
| `slides/*.md` | Eine Datei pro Folie: Texte, Layouttyp, Notizen, Timing, Quellen-IDs |
| `deck.json` | Übergreifende Deck-Metadaten |
| `SLIDE_TEMPLATE.md` | Kopiervorlage für eine neue Folie, nicht Teil des Decks |
| `slide_source.py` | Parser und Validierung des dokumentierten Markdown-Folienformats |
| `.gitlab-ci.yml` | Aktive Pages-Pipeline auf main: bauen, testen, nur Laufzeitdateien veröffentlichen |
| `build.py` | Generator; bestimmt seinen Ordner über `__file__` |
| `index.html` | Fertiges, generiertes Deck |
| `deck.css` | Farben, Fonts, Layouts, Skalierung und Druckansicht |
| `deck.js` | Interaktive Präsentationssteuerung |
| `test_deck.py` | Parser-/Strukturtests und optionale JavaScript-Zustandstests |
| `SOURCES.md` | Interne Referenzen und Aussagegrenzen |
| `REVIEW.md` | Aktualisierung und fachliche/visuelle/externe Freigabe |
| `DEMO.md` | Synthetisches Demo-Szenario, Ablauf, Grenzen, Fallback |
| `gitlab-pages.example.yml` | Referenzkopie der aktiven Pages-Konfiguration |

### Nach der Auslagerung

Den **gesamten Präsentationsordner** übernehmen, nicht nur die drei Hosting-Dateien.
Es gibt keine notwendige Verbindung zur ursprünglichen devkdesk-Anwendung.
Nicht die `.git`-Historie des Elternprojekts, dessen Anwendungsdateien, Sitzungstokens
oder temporären Python-Umgebungen mitkopieren. Die Auslagerung erledigt der Nutzer;
bislang wurden keine Dateien verschoben.

Alle folgenden Befehle gelten **direkt im ausgelagerten Präsentationsordner**:

```bash
python3 -B build.py
python3 -B test_deck.py
python3 -m http.server 8765 --bind 127.0.0.1 --directory .
```

Browser-Vorschau: http://localhost:8765

`build.py` und `test_deck.py` ermitteln ihre Dateien relativ zum eigenen Speicherort
und sind bereits unabhängig vom bisherigen Elternrepo. Das fertige HTML lädt CSS
und JavaScript relativ. Öffnen über `file://` ist ebenfalls vorgesehen.

`README.md` und beide Pipeline-Dateien verwenden inzwischen Pfade direkt aus
dem Präsentationsordner beziehungsweise Repository-Root. `.gitlab-ci.yml` ist
auf ausdrücklichen Auftrag aktiv; Pages bleibt auf Projektmitglieder beschränkt.
GitLab-CI-Lint hat die Konfiguration unter Version 19.4.3 ohne Fehler oder Warnungen
validiert. Eine öffentliche Freischaltung benötigt weiterhin einen eigenen Auftrag.

### Teststand

Im ursprünglichen Lauf waren **zehn Tests erfolgreich**: sechs Strukturtests und
vier JavaScript-Zustandstests mit einem DOM-Testdouble und optionalem `quickjs`.
Die reine Standard-Python-Variante läuft ohne Zusatzpakete, überspringt dann aber
die vier JavaScript-Tests. `quickjs` ist nur eine optionale Testabhängigkeit;
keine Laufzeit- oder Buildabhängigkeit des Decks.

Geprüft: eindeutige IDs, Quellenzuordnung, lokale Assets, generierter Stand,
Navigation und Grenzen, Hash-Fallback, Notizen/Übersicht, Resize und Touch.
**Nicht geprüft:** echtes Browser-Rendering, genaue Textumbrüche, verfügbare Fonts,
Beamerlesbarkeit, Fullscreen-Verhalten und tatsächlicher PDF-Druck.

## 7. Nächste Arbeitsschritte

1. **Auslagern und Start prüfen:** Ordner wurde in den eigenständigen Workspace
   übernommen; README- und Pipeline-Pfadbeispiele sind angepasst. Lokale Vorschau
   starten. Die Auslagerung ist kein
   Auftrag zur Veröffentlichung.
2. **Fachlicher Review mit den Speakern:** Schwerpunktsetzung, Rollen,
   Teamverlauf, Übergaben und offizielle Slotdauer bestätigen.
3. **Needs rückspiegeln:** Aggregierte Aussagen für die externe Darstellung mit
   den zuständigen Teams abstimmen, keine vertraulichen Details ergänzen.
4. **Bis Dezember aktualisieren:** Workshop-Zählung, freigegebenen devkcode-Stand,
   organisatorische Freigaben und den Stand der vorbereiteten Cloud-Begleitung prüfen.
5. **Demo entscheiden und proben:** synthetisches Repo nach `DEMO.md` vorbereiten,
   Testweg ohne Docker/Produktivsysteme verifizieren, echten Lauf mehrfach proben.
    Die Fallback-Folie zeigt geplante Prüffälle, keine Testergebnisse.
6. **Visuell abnehmen:** alle Folien mit Zielbrowser, Hausschriften und
   Beamerauflösung prüfen; anschließend Druck-/PDF-Ausgabe kontrollieren.
7. **Erst nach ausdrücklichem Auftrag hosten:** Sichtbarkeit festlegen, sämtliche
   HTML-Inhalte inklusive Notizen reviewen, nur freigegebene Assets publizieren.

Die detaillierten offenen Punkte stehen in `REVIEW.md`; diese Liste bei Fortschritt
mitpflegen und Entscheidungen/Status in `PLAN.MD` aktualisieren.

### Ergänzung nach der Wiederaufnahme · 06.11.2026

- Nutzerbild „DevOps, Internal Developer Platform und Produkt-Cluster“ als
  editierbare Folie `plattform-kontext` aufgenommen, direkt vor `unser-auftrag`.
- Produkt-Cluster, Monolithen, Vertriebs-/Verkaufsplattform, Querschnittsthemen und
  alle zehn IDP-Bausteine bleiben erhalten. Bausteine für Lesbarkeit neu angeordnet;
  Developer Relationship mit DevRel-Badge hervorgehoben. Quelle: U02.
- Keine neuen formalen Zuständigkeiten, Datenflüsse oder technischen Abhängigkeiten
  aus der Grafik ableiten. Bezeichnungen und externe Freigabe noch bestätigen.
- Timing unverändert: Teamaufbau eine statt zwei Minuten, neue Kontextfolie eine
  Minute; weiterhin 41 Minuten plus vier Minuten Puffer.
- Tests auf 26 Folien aktualisiert; Diagrammstruktur und Inhalte zusätzlich geprüft.
  Hash-/Navigationstests verwenden keine festen Demo- oder Endfolienindizes mehr.
- In diesem Workspace sieben Strukturtests erfolgreich; vier optionale
  JavaScript-Tests ohne `quickjs` übersprungen. Keine visuelle Browserabnahme.
- Keine erneute interne Quellenrecherche, keine Veröffentlichung oder Git-Aktion.

### Markdown-Umbau für händische Bearbeitung · 06.11.2026

- 26 Folien als einzelne Dateien unter `slides/` migriert. Die Nummer im
  Dateinamen bestimmt die Reihenfolge; stabile IDs erhalten die Direktlinks.
- `deck.json` enthält die bisherigen Deck-Metadaten. Die Sammeldatei `slides.json`
  wurde nach einem vollständigen Gleichheitsvergleich der geladenen Daten entfernt.
  Keine konkurrierenden Inhaltsquellen behalten.
- Patricks zwischenzeitliche Nutzeränderung auf der Titelfolie zu
  „Fachgebietsleiter · Plattformteam DevRel“ ist verlustfrei übernommen.
- `slide_source.py` liest ein bewusst kleines, dokumentiertes Format: einfache
  YAML-kompatible Kopfzeilen, Titel, optionale Einleitung, Karten, Kernaussage,
  Sprechernotizen, Terminaltext und JSON-Daten für das Plattformdiagramm.
  Kein allgemeiner YAML-/Markdown-Parser und keine neuen Paketabhängigkeiten.
- README erklärt das Bearbeiten, Umordnen und Ergänzen; `SLIDE_TEMPLATE.md`
  dient als Vorlage und wird außerhalb von `slides/` nicht ins Deck aufgenommen.
- `index.html` bleibt die generierte, offlinefähige Gesamtausgabe. Mit Ausnahme
  der übernommenen Rollenänderung ist das HTML gegenüber dem letzten Commit
  unverändert. Gestaltung, Navigation, Notizen und PDF-Regeln bleiben erhalten.
- 19 Parser-/Strukturtests erfolgreich, auch beim Aufruf aus dem Elternordner;
  vier JavaScript-Tests ohne das optionale `quickjs` übersprungen.
  HTML-Vergleich bytegenau bestätigt; Browserabnahme weiterhin offen.
- Umbau lag zunächst lokal; anschließender Auftrag zum Push und zur geschützten
  Pages-Vorschau siehe unten.

### Pages-Aktivierung und Push beauftragt · 06.11.2026

- Nutzer hat ausdrücklich „Git Pages einschalten und alles pushen“ beauftragt;
  damit wird der Markdown-Umbau einschließlich erhaltener Nutzeränderung übertragen.
- Projekt bleibt intern. Pages-Zugriff wurde auf `private` gesetzt, also nur für
  berechtigte Projektmitglieder nach GitLab-Anmeldung. Keine anonyme Veröffentlichung.
- `.gitlab-ci.yml` baut und testet auf dem Default-Branch und erstellt danach
  ein Pages-Artefakt ausschließlich aus `index.html`, `deck.css`, `deck.js`.
  CI-Artefakt-Downloads sind auf Developer und höhere Rollen begrenzt.
- Quellen, Originalgrafik, Markdown und Review-Dateien werden nicht als Pages-Assets
  ausgeliefert. Notizen sind weiter im HTML enthalten und für Pages-Berechtigte lesbar.
- GitLab 19.4.3, aktive Instanzrunner und serverseitiger CI-Lint geprüft.
  Auto DevOps bleibt deaktiviert. Pipeline und tatsächliche Bereitstellung sind
  nach dem Push zu verifizieren; eine technische Pages-Vorschau ist keine Externfreigabe.

## 8. Grenzen für Quellenzugriff und Veröffentlichung

### Vorstandspräsentation als Kontextquelle · 19.11.2026

- Verlinkte Pages-Präsentation anhand des GitLab-Quellstands `a4156386` vom
  06.07.2026 gelesen; Quelle S23 dokumentiert die übernommenen Aussagen.
- Bestehende Folien zu DevRel-Auftrag, Bedarfsanalyse, Einstiegshilfen und
  Developer Journey überarbeitet. Zwei Leitmotive: Teams in die Cloud begleiten
  und Wissen über Teamgrenzen hinweg teilen. Golden Path als empfohlener,
  wiederholbarer Weg; die Demo zeigt nur den Ausschnitt bis zum Review.
- Keine historischen Kennzahlen, Budgetforderungen, internen Teamdetails oder
  Freigabe-/Rollout-Behauptungen übernommen. Kein neuer Kickoff- oder Technikabgleich.
- Keine zusätzlichen Folien, keine geänderten IDs oder Zeiten. Draft 0.3 wurde
  zunächst lokal erstellt; Commit und Push wurden anschließend beauftragt.

### CI-Korrektur nach händischer Folienbearbeitung · 12.11.2026

- Job 25071986 bei Nutzercommit 508f2db scheiterte am exakten Vergleich der
  Teamkarten-Überschriften. Die gültige redaktionelle Anpassung hatte weder den
  Parser noch den Build beschädigt. Fehler lokal mit gezieltem Test reproduziert.
- Test prüft weiterhin vier Stationen, nichtleere Kartentexte und passende Quellen,
  schreibt aber keine konkreten Formulierungen vor. Nutzertexte und Nutzercommit
  bleiben unverändert erhalten; HTML wird aus der aktuellen Quelle neu generiert.
- Reparatur als separater KI-markierter Folgecommit für die bestehende
  Pages-Pipeline; keine Änderung von Sichtbarkeit oder Veröffentlichungsumfang.

### Inhaltliche Zeitleisten-Ergänzung · 12.11.2026

- Nutzerauftrag: relevante Inhalte der Confluence-Chat-Auswertung in das
  IT-Tage-Deck einarbeiten. Zugriff nur lesend über vorhandene Confluence-Route;
  keine Confluence-Schreibzugriffe, keine Jira-/Nexus-Abfragen.
- Teamfolie präzisiert den aggregierten Aufbau: erstes Halbjahr quasi eine Person,
  ab Juli zwei, ab Oktober drei, ab November vier. Keine Namens-/FTE-Historie.
- Bestehende Folie `ki-als-turbo` erzählt vier ausgewählte Stationen statt einer
  pauschalen Turbo-These: Cloud-Auftrag Januar, KI-Schwerpunkt Februar, parallele
  Cloud-Bedarfsanalyse und Toolarbeit Juli, Fokusklärung als Novemberthema.
  Die ID bleibt für Direktlinks unverändert.
- Neue Folie `warum-devkcode` vor der OpenCode/devkcode-Abgrenzung erklärt den
  historischen Bedarf nach begrenzter Agentenausführung, Sandbox-Erprobung und
  kleiner Auslieferung Ende Juli. Sekundärbericht, kein neuer Release-/Freigabebeleg.
- Lehren ergänzen Arbeitsumgebung/Lernzeit, Wartbarkeit/menschlichen Review und
  aktives Transferfeedback. Ausblick zeigt Fokusklärung und geplanten Pilot ab
  Januar 2027 mit begrenzter Begleitung, nicht zugesagte Roadmap oder neue Regeln.
- Workshop-Zählung anhand S16 v48 unverändert acht; heutiger Termin nur geplant.
  Kickoff-Themenseite S15 v12 bestätigt Vorbereitung, keine Ergebnisse.
- Keine Nachrichtenzahlen, Personenvergleiche, direkten Chat-Zitate, vertraulichen
  Teamkritiken, Budgetpotenziale oder unbestätigten Produktideen ins Deck übernommen;
  dies gilt ausdrücklich auch für die lesbaren HTML-Sprechernotizen.
- Draft 0.2 / Stand 12.11. zentral in `deck.json`; Generator nutzt die Version
  für alle Folienfußzeilen und die Übersicht statt eines fest codierten Draftstands.
- Jetzt 27 Folien (24 Hauptfolien, drei Backups). Weiterhin 41 Minuten plus vier
  Minuten Puffer: eine Minute für die neue Folie, Governance-Einordnung von zwei
  auf eine Minute gekürzt. Demo unverändert acht Minuten.
- Zunächst nur lokale Inhaltsänderung; anschließend ausdrücklich Commit und Push
  beauftragt. Die bestehende Pipeline aktualisiert dadurch die geschützte
  Pages-Vorschau. Konferenzfreigabe und visuelle Abnahme weiterhin offen.
- Build erfolgreich; 22 Parser-/Strukturtests bestanden, vier optionale
  JavaScript-Tests mangels `quickjs` übersprungen; `git diff --check` ohne Befund.

### Beauftragtes internes GitLab-Repository · 06.11.2026

- Nutzerentscheidung: GitLab-Untergruppe `devrel/presentations`, eigenständiges
  Projekt `it-tage-2026`, vollständige Arbeitsdateien direkt im Projekt-Root.
- Untergruppe (ID 19613) und Projekt (ID 14129) sind mit Sichtbarkeit **intern**
  angelegt: https://git.hv.devk.de/devrel/presentations/it-tage-2026
- Interne Sichtbarkeit einschließlich Quellen-/Review-Dateien wurde nach Hinweis
  auf die breitere Zugänglichkeit ausdrücklich gewählt.
- Beim ursprünglichen Repository-Auftrag waren Pages und Auto DevOps deaktiviert;
  Pages wurde erst auf den separat dokumentierten Folgeauftrag aktiviert.
  Auto DevOps bleibt deaktiviert, externe Freigabe bleibt ausstehend.
- Der Server hat beim Bootstrap einen eigenen Commit `07c2c36` mit `.gitignore`
  erzeugt. Diese Historie wird erhalten; Präsentationsimport als separater
  KI-markierter Commit. Kein Force-Push und keine Änderung bestehender Remotes.
- Originalgrafik `IDP DEVK.png` wird als Nutzerquelldatei mitgeführt, aber nicht
  in das vorgesehene Hosting-Artefakt aufgenommen.
- Lokaler Präsentationsordner ist mit den Git-Metadaten des neuen Klons verbunden;
  die bisherigen Inhaltsdateien wurden dabei nicht verschoben oder ersetzt.

Dieser Plan ist **keine Zugriffs- oder Publikationsfreigabe**. Die Sicherheits- und
Teamregeln der neuen Arbeitsumgebung gelten zusätzlich und haben Vorrang.

- Quellen weiter standardmäßig **nur lesend** nutzen. Confluence-Schreibzugriffe,
  Commits, Pushes, Projektanlage oder Hosting nicht aus diesem Plan ableiten.
- GitLab-Gitoperationen laufen in devkcode über transparentes Proxy-Auth.
  Niemals Repo-Remotes „reparieren“ oder Sitzungslocalhost-URLs darin speichern.
- Für GitLab-REST den konfigurierten Helper nutzen:
  `"$OPENCODE_CONFIG_DIR/scripts/gitlab-api.sh" --project <namespace/project> <endpoint>`.
  Keine Tokens oder Passwörter vom Nutzer anfordern und keine direkten API-Fallbacks.
- Confluence hatte in der ursprünglichen Sitzung bereits eine konfigurierte
  Credential-Route. Das garantiert keinen Zugang im neuen Projekt oder Lauf.
  Vor neuem Zugriff Proxy-Verfügbarkeit prüfen, ohne Tokens auszugeben.
- Confluence-Zugang bleibt eine bewusst zu verantwortende Sicherheitsentscheidung
  des Nutzers. Wenn keine Route eingerichtet ist: nicht still zugreifen, keine
  Secrets im Chat verlangen; Nutzer über Umfang und Eigenverantwortung informieren
  und Einrichtung außerhalb des Agenten abwarten.
- Mit aktiver Route Confluence über den lokalen Credential-Proxy und dessen
  erforderlichen Authorization-Header lesen, nicht über unauthentifizierten
  WebFetch oder den direkten Host. Echte Secrets nie in Dateien oder Chat kopieren.
- Jira und Nexus waren für diese Arbeit laut Teamregel nicht zu nutzen.
- Kein Browserzugriff auf interne GitLab-/Confluence-Dienste.
- KI-Beiträge müssen beim späteren Commit/MR markiert werden: Commit-Subject
  beginnt mit `[AI]`, Trailer `AI-Generated-By: devkcode/opencode`.
  GitLab-MRs über den vorgesehenen `create-ai-merge-request.sh`-Helper erstellen,
  mit `[AI]`-Titel, vorgeschriebenem KI-Banner und `ai-generated`-Label.

**Hosting-Whitelist:** `index.html`, `deck.css`, `deck.js` und explizit benannte
Porträts (`portraits/patrick.jpeg`).
`PLAN.MD`, `SOURCES.md`, `REVIEW.md`, `DEMO.md`, `slides/`, `deck.json`,
`SLIDE_TEMPLATE.md`, die Originalgrafik und Test-/Builddateien
sind nicht Bestandteil des vorgesehenen öffentlichen Artefakts. Auch die
Whitelist erst nach Freigabe veröffentlichen; Notizen bleiben im HTML enthalten.

## 9. Fertig-Kriterien für die Vortragsfassung

- Eingereichte Lernziele und beide Nutzer-Schwerpunkte sind nachvollziehbar erfüllt.
- Teamaufbau, Aktivitäten und Reifegrade sind korrekt datiert und belegt.
- Keine erfundenen Wirkungszahlen, Security-Freigaben oder Demo-Ergebnisse.
- Story und Timing sind zwischen den Speakern abgestimmt.
- Needs-Aggregation, Markenverwendung und externe Inhalte sind freigegeben.
- Demo plus ehrlicher Fallback funktionieren unter Vortragsbedingungen.
- Browser, Beamer, Notizen und PDF-Ausgabe sind tatsächlich getestet.
- Veröffentlichung erfolgt ausschließlich mit bestätigter Sichtbarkeit und Freigabe.

KI-unterstützt erstellt mit devkcode/opencode. Fachliche und externe Freigabe ausstehend.
