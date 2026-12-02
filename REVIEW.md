# Freigabe- und Aktualisierungsliste

**Draft 0.7 · Stand 24.11.2026 · nicht extern freigegeben.**

## Vorstellung · Draft 0.7

Zwei Vorstellungsfolien nach dem Titel, mit Kurzprofilen aus der Einreichung.
Patricks Porträt ist lokal eingebunden; Lofis Folie hat bis zur Lieferung einen
Platzhalter. Die Folienfußzeile zeigt die Namen statt der Draftnummer.

## Auftakt · Draft 0.6

Neue Folie „Was ist DevRel?“ nach der Cloud-Einstiegsfrage: allgemeine Definition
mit Dialog, praktischer Unterstützung und Community-Arbeit (S25). Das Cloud-Beispiel
und die Abgrenzung zu DPE und DX stehen in den Notizen. Die spätere Auftragsfolie
bleibt für die konkrete DEVK-Rolle zuständig. Eine Minute
aus der Folie zu den Cloud-Hürden in den Auftakt verschoben; Gesamtzeit unverändert.

## Kickoff-Abgleich · Draft 0.5

Ergebnisentwurf zum Workshop vom 19.11. gelesen (S24, v1 vom 23.11.). Das Deck
trennt den dokumentierten ersten Fokus von einem Planungsexperiment und offenen
Verantwortungs-/Messfragen. Keine internen Kontaktwege, To-dos oder Zielteamnamen
aus dem Kickoff übernommen. Der Workshop- und devkcode-Release-Stand wurde dabei
nicht erneut abgeglichen.

## Design- und Inhaltsreview · Draft 0.4

| Befund | Änderung |
|---|---|
| Teamaufbau und KI-Einstieg waren zwei ähnlich erzählte Chronologien. | Der Teamaufbau zeigt die ungefähre Entwicklung der Teamgröße; die KI-Zeitleiste endet im Juli mit zwei parallelen Arbeitssträngen. |
| Sandboxing, Kennzeichnung und organisatorische Freigabe wirkten wie gleichartige Schutzschichten. | Die Architekturskizze trennt Mensch, Agentenprozess und Zugriffsgrenzen. Die Folien unterscheiden technische Begrenzung, Nachvollziehbarkeit und Freigabe. |
| Demo und Fallback beschrieben vor allem den Ablauf. | Das Java-Beispiel zieht sich von der Agentenerklärung bis zur Demo. Der Fallback zeigt konkrete Soll-Fälle und gibt sich nicht als Testlauf aus. |
| Gleichförmige Karten, viel wiederholte Rahmeninformation und eine dauerhaft sichtbare Steuerung im Vollbild. | Schlanker Kopf und Fuß, neutralere Kartenflächen, klarer Fokus auf die belegte Workshop-Zahl und Vollbild mit einblendbarer Steuerung. |

In Draft 0.4 blieben Folien-IDs, 24 Hauptfolien plus drei Backups und der Zeitplan erhalten.
Der Review verwendet die dokumentierte Quellenlage; Kickoff, Pilot, Release- oder
Freigabestand wurden nicht erneut recherchiert. Nächste visuelle Checks: Schriftfallback
und Überläufe bei 1280×720, Vollbild per Maus und Tastatur, anschließend der PDF-Druck.

## Vor der nächsten Version

- [ ] Offiziellen Slot bestätigen; derzeit 45 Minuten mit zwei Minuten Puffer.
- [ ] Speaker-Rollen und Übergaben mit Lofi und Patrick abstimmen.
- [ ] Lofis Porträt ergänzen und externe Verwendung beider Fotos abstimmen.
- [ ] Teamverlauf bestätigen: „erstes Halbjahr quasi eine Person, seit November vier“.
- [ ] Ergänzte Monatschronologie und devkcode-Entstehung aus der Chat-Auswertung fachlich und für externe Darstellung bestätigen. Keine Rohchat-Vollständigkeit oder Produktfreigabe daraus ableiten.
- [x] Kickoff-Ergebnisentwurf vom 19.11. auswerten und Ausblick aktualisieren.
- [ ] Aktuellen Stand, geplanten Zeitpunkt und externe Darstellbarkeit der ersten Cloud-Begleitung vor Konferenzeinsatz bestätigen.
- [ ] Aggregierte Needs mit den zuständigen Teams vor externem Einsatz rückspiegeln.
- [ ] Geschärften DevRel-Auftrag und Golden Path als Zielbild mit den Speakern abstimmen; Juli-Deck nicht als Nachweis eines aktuellen Rollouts behandeln.
- [ ] Neue Plattform-Kontextfolie gegen das Nutzerbild prüfen; Bezeichnungen, Einordnung und externe Freigabe bestätigen. DevRel-Hervorhebung ist redaktionell, keine neue organisatorische Zuständigkeit.
- [ ] Workshop-Zählung bis Dezember erneut prüfen; offene Einträge nicht automatisch zählen.
- [ ] Aktuelle devkcode-Funktionen und Grenzen anhand eines freigegebenen Release prüfen.
- [ ] Aktuellen organisatorischen Freigabestatus mit Security/Governance abstimmen.
- [ ] Demo-Szenario entscheiden und das synthetische Repo samt Testweg vorbereiten.
- [ ] Demo mindestens zweimal unter realistischen Netz-/Beamerbedingungen durchlaufen.
- [ ] Bei gewünschter Aufzeichnung: echten Lauf aufnehmen, datieren und freigeben.
- [ ] DEVK-Logo, Hausschriften und Konferenzgestaltung abnehmen lassen.
- [ ] Layout aller Folien im Zielbrowser prüfen, auch mit Font-Fallback und bei 1280×720.
- [ ] Vollbild, Tastatur, Notizpanel, Touch und PDF-Druck visuell prüfen.

## Vor externer Veröffentlichung

- [ ] Sichtbarkeit festlegen: nur interne Vorbereitung oder öffentliches Konferenzdeck?
- [ ] **Alle HTML-Inhalte einschließlich Sprechernotizen** auf externe Eignung prüfen.
- [ ] Interne Review-Dateien nicht in den Pages-Artefaktordner übernehmen.
- [ ] Public-Links/QR-Codes nur zu ausdrücklich freigegebenen Ressourcen ergänzen.
- [ ] Pages-Zugriffsschutz getrennt prüfen; `noindex` und versteckte Notizen schützen nichts.
- [ ] Erst nach explizitem Auftrag ein Projekt anlegen, committen, pushen oder deployen.

Repository-Auftrag vom 06.11.2026: Nutzer hat Untergruppe
`devrel/presentations` und Projekt `it-tage-2026` mit Sichtbarkeit **intern** sowie
Übertragung der vollständigen Arbeitsdateien beauftragt. Untergruppe und Projekt
sind angelegt. Separater Auftrag zur Pages-Aktivierung und zum Push aller
Änderungen liegt inzwischen ebenfalls vor: geschützte Vorschau für
Projektmitglieder (`pages_access_level=private`), automatische Bereitstellung von
`main` über `.gitlab-ci.yml`. Nur die Laufzeitdateien laut Whitelist gehören ins
Artefakt; die im HTML enthaltenen Notizen bleiben lesbar. Keine externe Freigabe und
kein Auftrag zur öffentlichen Freischaltung.

## Technische Prüfung dieses Drafts

Rechercheabgleich am 12.11.: Einstieg der Chat-Auswertung und alle vier Unterseiten
gelesen; Workshop-Übersicht v48 und Kickoff-Themensammlung v12 erneut geprüft.
Acht Workshop-Termine weiterhin belegt; Termin 12.11. noch als geplant geführt.
Kickoff-/Feedback-/Priorisierungsvorschläge sind keine bereits beschlossenen Prozesse.
Anschließender Nutzerauftrag: diese Ergänzung committen und pushen; die bestehende
Pipeline aktualisiert damit die geschützte Pages-Vorschau. Keine öffentliche Freigabe.

Automatisierbar: Markdown-Parser samt Metadaten-/Abschnittsvalidierung, eindeutige
IDs und Dateireihenfolge, Karten/Links/Code/Diagramm, HTML-Struktur, lokale
Abhängigkeiten, Quellenzuordnung, generierte Inhalte, JavaScript-Navigation und
Zustandswechsel in einer DOM-Testdouble.
Nicht dadurch belegt: echtes Rendering, Fontverfügbarkeit, Beamerlesbarkeit,
Fullscreen-API-Verhalten oder PDF-Paginierung im Zielbrowser.

Keine Behauptung einer bereits gehaltenen oder getesteten Live-Demo.
