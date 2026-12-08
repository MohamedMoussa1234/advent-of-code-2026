## Riddle to be repeated due to time constraints 


def kleinste_laenge(code):
    for p in range(1, len(code) + 1):          # Länge 1, 2, 3, ... ausprobieren
        passt = True
        for start in range(p):                 # jede Position im Muster
            farben = set()                     # bekannte Farben an dieser Stelle
            for i in range(start, len(code), p):   # start, start+p, start+2p, ...
                if code[i] != "?":
                    farben.add(code[i])
            if len(farben) > 1:                # zwei verschiedene Farben -> geht nicht
                passt = False
                break
        if passt:
            return p                           # erste passende Länge = Minimum

with open("Day_4_Data.txt", "r") as f:
    zeilen = f.read().splitlines()

summe = 0
for code in zeilen:
    summe += kleinste_laenge(code)
print(summe)