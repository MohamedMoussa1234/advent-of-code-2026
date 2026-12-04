d = {}

with open("Day_One_Data.txt", "r") as file:
    for i in file:
        data = int(i.strip())
        if data not in d:
            d[data] = 1   
        else:
            d[data] += 1

sort = sorted(d.items(), key=lambda paar: paar[1], reverse=True)
print(sort[:3])