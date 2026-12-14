puertos = [21, 22, 80, 443]

print(puertos[0])
print(puertos[-1])

print(puertos[1:3])
print(puertos[:2])
print(puertos[::-1])

print(len(puertos))

puertos.append(8080)
print(puertos)
puertos.remove(22)
print(puertos)
print(len(puertos))


