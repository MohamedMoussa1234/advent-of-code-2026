# d = {}

# with open("Day_1_Data.txt", "r") as file:
#     for i in file:
#         data = int(i.strip())
#         if data not in d:
#             d[data] = 1
#         else:
#             d[data] += 1

# sort = sorted(d.items(), key=lambda paar: paar[1], reverse=True)

# ergebnis = 1
# for i in sort[:3]:
#     ergebnis *= i[0]
# print(ergebnis)


d = {}

with open("Day_1_Data.txt", "r") as file: 
    for i in file:
        data = int(i.strip())
        if data in d: 
            d[data] += 1
        else:
            d[data] = 1

sort = sorted(d.items(), key=lambda paar: paar[1], reverse=True) ## pls check

ergebnis = 1 
for i in sort[:3]:
    ergebnis *= i[0] ## pls check
print(ergebnis)

