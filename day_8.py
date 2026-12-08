seed = "grbnkwpq"
start = 0
for i in range(0, 1349 + 16):
    reverse = seed[start : start + i + 1]
    start += 1
    seed = seed + reverse[::-1]
print("part one: ", seed[1348 : 1348 + 16])
