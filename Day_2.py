## ===== Plan Day 2 =====
## 1. Daten einlesen
##    - waypoints: der Ring, z. B. "roygbv..." -> Index = Position auf dem Ring
##    - program:   die Reihenfolge der Ziele des Roboters
##
## 2. Startwerte
##    - position = 0  -> wo der Roboter gerade steht
##    - total = 0     -> alle gelaufenen Meilen zusammen
##
## 3. Für jedes Ziel im program:
##    - Position des Ziels im Ring finden
##    - Distanz = Schritte von position bis Ziel (nur vorwärts)
##    - total um diese Distanz erhöhen
##    - position = Ziel (NICHT auf 0 zurücksetzen!)
##
## 4. Ring-Problem: Ende des Rings -> weiter bei 0
##    -> kein langes Array nötig, Modulo % benutzen
##
## 5. Erst mit dem Beispiel testen (violet = 5 Meilen), dann echter Input
## 6. print(total)