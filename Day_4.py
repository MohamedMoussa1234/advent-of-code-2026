# Day 4: Repair Barcodes
# Input: one barcode per line (Day_4_Data.txt)
# Colors: r, o, y, g, b, v
# "?" = wildcard, any color is allowed there.
#
# The printer repeats a short pattern over and over.
# Cost = length of that pattern (number of instructions).
# Goal per barcode: find the SMALLEST pattern length p
# that can reproduce the barcode.
#   Example: o??v???y -> p = 5 (e.g. "ovyvo")
#
# Idea: try p = 1, 2, 3, ... and stop at the first p that works.
# TODO: when does a p "work"? (group positions by i % p ...)
#
# Answer = sum of the smallest p over all barcodes (check the puzzle!)

def kleinste_laenge(code):                      # Funktion: kleinste Musterlänge für EINEN Barcode finden
     for p in range(1, len(code) + 1):           # Vermutung p = 1, 2, 3, … bis len(code) (das klappt immer)
         passt = True                            # Annahme: p funktioniert, bis wir einen Konflikt finden
         for start in range(p):                  # jede Gruppe 0 … p-1 (= jede Instruktion im Muster)
             farben = set()                      # leere Menge: welche echten Farben sind in dieser Gruppe?
             for i in range(start, len(code), p):  # alle Positionen dieser Gruppe: start, start+p, start+2p, …
                 if code[i] != "?":              # Joker ignorieren, er passt zu allem
                     farben.add(code[i])         # echte Farbe merken (ein set speichert jede Farbe nur einmal)
             if len(farben) > 1:                 # mehr als eine echte Farbe in der Gruppe → Konflikt
                 passt = False                   # p ist also falsch
                 break                           # restliche Gruppen nicht mehr prüfen, nächstes p probieren
         if passt:                               # keine Gruppe hatte einen Konflikt
             return p                            # erstes passendes p = kleinstes p → zurückgeben

 with open("Day_4_Data.txt", "r") as f:          # Datei zum Lesen öffnen ("r" = read), schließt sich danach automatisch
     zeilen = f.read().splitlines()              # ganzen Text lesen und an Zeilenumbrüchen in eine Liste aufteilen

 summe = 0                                       # Startwert für die Gesamtsumme
 for code in zeilen:                             # jeden Barcode einzeln durchgehen
     summe += kleinste_laenge(code)              # seine kleinste Länge zur Summe addieren
 print(summe)                                    # Ergebnis ausgeben