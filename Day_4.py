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


with open("Day_4_Data.txt", "r") as file:
    rows = file.read().striplines()

def smallest_length(code)
    for p in range(1, len(code) + 1):
        




## Riddle to be repeated due to time constraints 

# def kleinste_laenge(code):                      # Funktion: kleinste Musterlänge für EINEN Barcode finden
#     for p in range(1, len(code) + 1):           # Vermutung p = 1, 2, 3, … bis len(code) (das klappt immer)
#         passt = True                            # Annahme: p funktioniert, bis wir einen Konflikt finden
#         for start in range(p):                  # jede Gruppe 0 … p-1 (= jede Instruktion im Muster)
#             farben = set()                      # leere Menge: welche echten Farben sind in dieser Gruppe?
#             for i in range(start, len(code), p):  # alle Positionen dieser Gruppe: start, start+p, start+2p, …
#                 if code[i] != "?":              # Joker ignorieren, er passt zu allem
#                     farben.add(code[i])         # echte Farbe merken (ein set speichert jede Farbe nur einmal)
#             if len(farben) > 1:                 # mehr als eine echte Farbe in der Gruppe → Konflikt
#                 passt = False                   # p ist also falsch
#                 break                           # restliche Gruppen nicht mehr prüfen, nächstes p probieren
#         if passt:                               # keine Gruppe hatte einen Konflikt
#             return p                            # erstes passendes p = kleinstes p → zurückgeben

# with open("Day_4_Data.txt", "r") as f:          # Datei zum Lesen öffnen ("r" = read), schließt sich danach automatisch
#     zeilen = f.read().splitlines()              # ganzen Text lesen und an Zeilenumbrüchen in eine Liste aufteilen

# summe = 0                                       # Startwert für die Gesamtsumme
# for code in zeilen:                             # jeden Barcode einzeln durchgehen
#     summe += kleinste_laenge(code)              # seine kleinste Länge zur Summe addieren
# print(summe)                                    # Ergebnis ausgeben


# Funktion: findet für EINEN Barcode die kürzeste Musterlänge,
# mit der der Drucker ihn nachdrucken kann.
def kleinste_laenge(code):

    # p = 1, 2, …, len(code)
    # Wir raten die Musterlänge: erst 1, dann 2 usw.
    # Spätestens bei der vollen Barcode-Länge klappt es immer.
    for p in range(1, len(code) + 1):

        # Wir gehen erst mal davon aus, dass diese Länge funktioniert.
        passt = True

        # start = 0, 1, …, p-1
        # Das Muster hat p Stellen. Jede Stelle ist eine Gruppe,
        # wir prüfen die Gruppen nacheinander.
        for start in range(p):

            # Leere Sammelbox für die echten Farben dieser Gruppe.
            farben = set()

            # i = start, start+p, start+2p, … (solange i < len(code))
            # Wir springen immer um p weiter und landen so nur auf
            # Positionen, die dieselbe Musterstelle bekommen.
            for i in range(start, len(code), p):

                # Ein ? ist ein Joker und stört nie, also überspringen.
                if code[i] != "?":
                    # Echte Farbe in die Box legen (doppelte zählen nur einmal).
                    farben.add(code[i])

            # len(farben) > 1
            # Liegen zwei verschiedene Farben in der Box, müsste der Drucker
            # an derselben Musterstelle zwei Farben drucken. Unmöglich.
            if len(farben) > 1:
                passt = False   # diese Länge ist raus
                break           # restliche Gruppen sparen, nächste Länge testen

        # Keine Gruppe hatte einen Widerspruch: Länge passt.
        # Weil wir von klein nach groß testen, ist es die kleinste.
        if passt:
            return p


# Datei öffnen ("r" = nur lesen). "with" schließt sie danach selbst.
with open("Day_4_Data.txt", "r") as f:
    # Ganzen Text lesen und an jedem Zeilenumbruch zerschneiden:
    # Ergebnis ist eine Liste, ein Barcode pro Eintrag.
    zeilen = f.read().splitlines()

# Zähler für das Endergebnis, startet bei 0.
summe = 0

# Jeden Barcode einzeln nehmen ...
for code in zeilen:
    # ... seine kleinste Musterlänge ausrechnen und aufaddieren.
    summe += kleinste_laenge(code)

# Gesamtsumme = Antwort fürs Puzzle.
print(summe)