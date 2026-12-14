puertos = [21, 22, 80, 443]
print("Inicial:", puertos)

puertos.append(25)
puertos.append(53)
print("Después de append:", puertos)

puertos.remove(80)
print("Después de remove(80):", puertos)

print("Primero:", puertos[0], "| Último:", puertos[-1])
print("Los dos del medio:", puertos[1:3])
print("Cantidad:", len(puertos))

puertos.remove(9999)
