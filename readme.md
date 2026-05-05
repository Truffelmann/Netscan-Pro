# NetScan-Pro 
CLI-Tool für die automatisierte Netzwerkprüfung
NetScan-Pro ist ein in Python entwickeltes Werkzeug, um Netzwerkgeräte während einer Inbetriebnahme schnell auf Erreichbarkeit und Grundkonfiguration zu prüfen. Es automatisiert den Validierungsprozess von der IP-Liste bis zum
fertigen Port-Bericht.

## Key Features
 - Ping-Check: Automatisierte Erreichbarkeitsprüfung via Subprozessen.
 - Hostname-Lookup: Universelle DNS-Auflösung ohne externe Abhängigkeiten.
 - Port-Scan: Effiziente Prüfung von SSH (22) und HTTP (80) mittels nativer Sockets.
 - JSON-Input: Strukturierte Geräteverwaltung für professionelle Workflows.
 - Dual-Logging: Ausführliche technische Logs und kompakte Ergebnis-Übersichten.

## Installation & Voraussetzungen
 - Python 3.x
 - Linux-Umgebung (für den System-Ping)

## Benutzung
 1. Erstelle eine Geräte-Liste (siehe ips_template.json).
 2. Starte den Scan über das Terminal:

python3 netscan.py <deine_liste.json> <bericht_name.log>

---

