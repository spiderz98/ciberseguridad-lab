puertos = [443, 21, 80, 22, 80, 25]

print(puertos.count(80))
print(21 in puertos)
print(8080 in puertos)

puertos.sort()
print(puertos)
puertos.sort(reverse=True)
print(puertos)

for p in puertos:
    print(p)
