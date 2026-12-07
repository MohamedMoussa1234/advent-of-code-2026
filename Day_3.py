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