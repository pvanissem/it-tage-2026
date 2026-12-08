---
id: warum-devkcode
chapter: Sichere Nutzung von OpenCode
layout: comparison
minutes: 2
sources: [S13, S20, S28, S29, S30]
---

# OpenCode sicher nutzen: Welche Sandbox?

Ein Coding-Agent soll im Projekt arbeiten, aber nicht auf den ganzen Rechner zugreifen.

## Tabelle

> auswahl: nono.sh

| | nono.sh | Docker Sandboxes (sbx) | NVIDIA OpenShell |
|---|---|---|---|
| Isolation | Kernel-Sandbox: Landlock (Linux), Seatbelt (macOS) | microVM mit eigenem Kernel je Agent | Sandbox-Runtime mit Supervisor und Gateway |
| Aufwand am Notebook | ein Befehl, kein Container, keine VM | sbx-CLI, eine VM pro Agent | Gateway plus Docker, Podman oder Kubernetes |
| Regeln | Profile für Pfade und Netz, auch für OpenCode | Netzwerkregeln; zentrale Policies kostenpflichtig | YAML-Policies, standardmäßig alles verboten |
| Lizenz | Open Source | lokal kostenlos, Cloud kostenpflichtig | Open Source |
| Unser Fazit | leichtgewichtig, direkt auf dem Entwicklerrechner | starke Isolation, aber VM-Overhead | eher für Plattform- und Cluster-Betrieb |

## Kernaussage

Wir haben uns für nono.sh entschieden: Der Kernel setzt die Grenzen durch – ohne Container oder VM.

## Sprechernotizen

Sprecher: Patrick

Mit der Frage einsteigen: Welche Rechte braucht ein Coding-Agent auf dem Entwicklerrechner wirklich? Dann die drei Kandidaten zeilenweise vergleichen. Docker Sandboxes isolieren am stärksten, kosten aber eine VM pro Agent. OpenShell ist eher für den Betrieb auf Plattform- oder Cluster-Ebene gedacht. nono nutzt die Sandbox-Mechanismen des Betriebssystems direkt, startet mit einem Befehl und bringt fertige Profile für OpenCode mit. Die Angaben zu Docker und NVIDIA sind Herstellerangaben, keine eigene Sicherheitsbewertung. Dann anhand der Grafik zeigen, wo die Grenzen der Sandbox tatsächlich greifen.
