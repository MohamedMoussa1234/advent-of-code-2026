d ={}

with open("Day_1_Data.txt", "r") as file: 
    for i in file: 
        data = int(i.strip())
        if data in d:
            d[data] += 1
        else:
            d[data] = 1

sortIds = sorted(d.items(), key=lambda paar: paar[1], reverse=True)

ergebnis = 1 
for i in sortIds[:3]:   
        ergebnis *= i[0]
print(ergebnis)

# ===== Learnings Day 1 =====
# 1. Erst überlegen, WAS ich wo speichern will -> ID + Anzahl ------> in "d {}"
#    -> d = {} ist ein Dictionary (wie HashMap in Java), Key = ID, Value = Anzahl
#       -> d[data] = 1 legt an, d[data] += 1 zählt hoch
#
# 2. Durch ein Dict laufen gibt nur die Keys -> .items() liefert Paare (ID, Anzahl), die wir dann nuten können, um sie zu sortieren durch verweis ---> i[X]
#
#  3. sorted(liste, key=..., reverse=True)
#    -> sorted läuft selbst durch die Liste, key bekommt EIN Element
#    -> lambda paar: paar[1] = Mini-Funktion statt def, sortiert nach Anzahl
#    -> Standard ist aufsteigend, reverse=True = größte zuerst
# 4. sort[:3] = die ersten 3 ([3:] wäre alles AB 3)
# 5. ergebnis = 1, dann for-Schleife mit ergebnis *= i[0] (i[0] = ID)