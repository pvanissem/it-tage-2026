---
id: leitplanken
chapter: Sichere Nutzung von OpenCode
layout: picture
minutes: 2
sources: [S26]
picture: pictures/sandbox-isolation.svg
picture-alt: Auf dem Entwicklernotebook läuft der KI-Agent in einer Sandbox mit begrenztem Projektzugriff. Ein Proxy vermittelt Zugriffe auf freigegebene Ziele, Anmeldedaten werden getrennt verwaltet. Der Browser erreicht den Agenten über einen Reverse Proxy.
---

# Foundation: Sandbox und Isolation

Kontrollierte Übergänge zwischen Agent, Host und externen Diensten

## Kernaussage

Vereinfachte Sicherheitsgrenzen; auch lokale LLM-Provider sind möglich. Pfeile zeigen die Zugriffsrichtung, keine pauschale Freigabe.

## Sprechernotizen

Sprecher: Patrick

In der Grafik zuerst die Sandbox auf dem Notebook zeigen: freigegebene Projektpfade statt Zugriff auf den ganzen Rechner. Dann den Proxy erklären: Er vermittelt Zugriffe auf freigegebene Ziele und trennt Anmeldedaten vom Agentenprozess. Die Pfeile zeigen mögliche Wege, keine Freigaben eines konkreten Profils. Den Browserpfad nur bei Bedarf erläutern.

Übergabe an Lofi: „Die Sandbox begrenzt, was der Agent darf. Lofi, wie lernen Teams, ihn im Alltag sinnvoll einzusetzen?“
