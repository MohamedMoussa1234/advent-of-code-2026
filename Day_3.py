"""Day 3: Foggy Forest"""

# Analyze your map of all the trees in the area. How many squares does the map contain?

# --- Approach ---
# The map is a 2D grid: grid[row][col]
#
# 1. Go through every row r
# 2. Find a tree (#) in that row at column c1
# 3. Find a second tree to the right of it at column c2
# 4. Calculate the distance: d = c2 - c1
# 5. Look exactly d rows below (row r + d):
#    Is there also a tree at c1 AND at c2?
#    -> Yes: square found, counter + 1

with open("Day_3_Data.txt", "r") as forest:
    rows = forest.read().splitlines()

height = len(rows)          # Anzahl Zeilen
width = len(rows[0])        # Anzahl Spalten
count = 0

for r in range(height):                     # jede Zeile
    for c1 in range(width):                 # erste Spalte
        for c2 in range(c1 + 1, width):     # zweite Spalte, immer rechts von c1
            d = c2 - c1                     # Seitenlänge des Quadrats
            if r + d >= height:             # untere Kante wäre außerhalb der Karte
                continue                    # -> überspringen
            if (rows[r][c1] == "#" and         # oben links
                rows[r][c2] == "#" and         # oben rechts
                rows[r + d][c1] == "#" and     # unten links
                rows[r + d][c2] == "#"):       # unten rechts
                count += 1

print(count)

"""
with open("Day_3_Data.txt", "r") as forest:
Öffnet die Datei zum Lesen ("r" = read). with schließt sie danach automatisch, wie try-with-resources in Java.

rows = forest.read().splitlines()
.read() holt den ganzen Text als einen String. .splitlines() schneidet ihn an jedem Zeilenumbruch auf. Ergebnis: eine Liste mit 141 Strings, einer pro Zeile.

height = len(rows)
Wie viele Zeilen gibt es? → 141

width = len(rows[0])
Wie viele Zeichen hat die erste Zeile? → 141

count = 0
Hier zählen wir die gefundenen Quadrate.

for r in range(height):
r läuft von 0 bis 140, das ist die aktuelle Zeile.

for c1 in range(width):
c1 läuft von 0 bis 140, das ist die linke Spalte.

for c2 in range(c1 + 1, width):
c2 startet eins rechts von c1 und läuft bis 140, das ist die rechte Spalte.

d = c2 - c1
Der Abstand zwischen links und rechts, also die Seitenlänge.

if r + d >= height:
Wäre die untere Zeile außerhalb der Karte? Die letzte gültige Zeile ist 140, also ist alles ab 141 zu weit.

continue
Dann diese Kombination überspringen und mit dem nächsten c2 weitermachen.

if (rows[r][c1] == "#" and
Oben links ein Baum?
rows[r][c2] == "#" and
Oben rechts ein Baum?
rows[r + d][c1] == "#" and
d Zeilen tiefer, links ein Baum?
rows[r + d][c2] == "#"):
d Zeilen tiefer, rechts ein Baum?
Nur wenn alle vier stimmen, ist die Bedingung wahr.

count += 1
Quadrat gefunden, Zähler eins hoch.

print(count)
Nachdem alle Schleifen fertig sind: Ergebnis ausgeben.
""