## ===== Plan Day 2 =====
## 1. Daten
##    - waypoints = "roygbv"  -> nur 6 Farben, Index 0-5 = Position im Ring
##    - program: Input-Datei einlesen (eine lange Zeile, strip() nicht vergessen)
##
## 2. Startwerte
##    - position = 0  -> Roboter startet auf r (Index 0)
##    - total = 0     -> alle gelaufenen Meilen zusammen
##
## 3. Für jeden Buchstaben im program:
##    - Index der Zielfarbe in waypoints finden
##    - Distanz = Schritte vorwärts von position bis Ziel (Modulo %, Ring hat Länge 6)
##    - SONDERFALL: gleiche Farbe -> Distanz ist 6, nicht 0 ("very next waypoint")
##    - total += Distanz
##    - position = Index des Ziels (NICHT auf 0 zurücksetzen!)
##
## 5. Dann echter Input, print(total)

"""waypoint = ["r", "o", "y", "g", "b", "v"]
position = 0
traveled = 0

with open("Day_2_Data.txt", "r") as file:
    program = file.read().strip()"""

## Learnings für diesen Schritt festgehalten:
    ## Schleife über das, was abgearbeitet wird (program), suchen in dem, was nachgeschlagen wird (waypoint).
    ## Die Schleifenvariable (i) ist dein Suchbegriff, sie ändert sich bei jeder Runde.

"""for i in program:                 # durch die BEFEHLE gehen
    ziel = waypoint.index(i)      # wo steht dieser Buchstabe im Ring?
    if ziel == position:
        travel = 6 
        ## position bleibt gleich, d.h. muss nichts ergänzt werden
        traveled += travel 
    else:
        travel = (ziel - position) % 6 
        position = ziel
        traveled += travel  
print(traveled)"""

    
## Distanz = (ziel - position) % 6  -> immer zwischen 0 und 5
## Von 2 ("y") nach 5 ("v"): (5 - 2) % 6 = 3
## Von 5 ("v") nach 2 ("y"): (2 - 5) % 6 = -3 % 6 = 3
## Von 1 ("o") nach 5 ("v"): (5 - 1) % 6 = 4
## Von 5 ("v") nach 1 ("o"): (1 - 5) % 6 = -4 % 6 = 2


waypoint = ["r", "o", "y", "g", "b", "v"]
position = 0
traveled = 0

with open("Day_2_Data.txt", "r") as file:
    program = file.read().strip()

for i in program:                 # durch die BEFEHLE gehen
    ziel = waypoint.index(i)      # wo steht dieser Buchstabe im Ring?
    if ziel == position:
        travel = 6 
        ## position bleibt gleich, d.h. muss nichts ergänzt werden
        traveled += travel 
    else:
        travel = (ziel - position) % 6 
        position = ziel
        traveled += travel  
print(traveled)