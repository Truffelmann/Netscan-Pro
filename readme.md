  Projekt-Titel: "NetScan-Pro" (CLI-Tool für RZ-Inbetriebnahme)

  Das Ziel:
  Ein Python-Tool, das dir hilft, die Erreichbarkeit und Grundkonfiguration von Netzwerkgeräten (Switche, Server-Nodes) in einem neuen Rack schnell zu validieren.

  Die funktionalen Anforderungen (Schritt für Schritt):

   1. Input-Verarbeitung (Lists & Dictionaries):
       * Das Tool liest eine Liste von Ziel-IPs (z.B. deine Switche in einem Rack) aus einer .txt oder .json Datei ein.

   2. Konnektivitäts-Check (Subprocesses):
       * Das Programm führt für jede IP einen automatischen ping aus.
       * Lerneffekt: Du lernst, wie Python mit dem Betriebssystem interagiert.

   3. Port-Scan (Socket-Programmierung):
       * Prüfe, ob der SSH-Port (22) oder HTTP-Port (80) offen ist.
       * Lerneffekt: Grundlegendes Verständnis von TCP/IP in Python.

   4. Bericht-Erstellung (File I/O):
       * Speichere das Ergebnis in einer sauberen report.log Datei: 
           * 192.168.1.1 - ONLINE - SSH OPEN
           * 192.168.1.2 - OFFLINE
           
   5. OOP-Struktur (Klassen):
       * Erstelle eine Klasse NetworkDevice, die Attribute wie ip, hostname und status hat.
       * Lerneffekt: Du wendest dein OOP-Wissen von boot.dev direkt an.

  ---

  Der "Lern-Fahrplan" für dieses Projekt (ohne Claude-Copy-Paste):

  Wenn du feststeckst, stell Claude/Gemini nur diese Fragen:

   * Frage 1: "Wie öffne ich in Python eine Textdatei und speichere jede Zeile in einer Liste?"
   * Frage 2: "Wie kann ich in Python einen Shell-Befehl wie 'ping' ausführen und das Ergebnis in einer Variable speichern?"
   * Frage 3: "Wie kann ich mit der socket-Library prüfen, ob ein bestimmter Port an einer IP-Adresse antwortet?"

