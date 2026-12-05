from itertools import product

comb = product("AB", repeat=4)

for p in comb:
    print(p)
