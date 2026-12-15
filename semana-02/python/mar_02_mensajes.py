puertos = [21, 22, 80, 443]

for p in puertos: 
    print(f"Revisando el puerto {p}")

puertos.append(80)
puertos.sort()

for p in puertos:
    print(f"Puerto {p} | está en la lista: {p in puertos}")

for p in puertos:
    print(f"Puerto {p} aparece {puertos.count(p)} vez")

