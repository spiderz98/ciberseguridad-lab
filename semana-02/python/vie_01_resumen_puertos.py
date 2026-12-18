servicios = {21: 'FTP', 22: 'SSH', 25: 'SMTP', 53: 'DNS', 80: 'HTTP', 443: 'HTTPS', 8080: 'HTTP alternativo'}
cifrados = [22, 443]
observados = [443, 80, 53, 443, 22, 22, 21, 9999, 80, 25, 443, 8080]

conteo = {}
for p in observados: 
    conteo[p] = conteo.get(p, 0) + 1

print(conteo) 

for puerto, veces in conteo.items():
    servicio = servicios.get(puerto, "desconocido")
    print(f"Puerto {puerto} ({servicio}): {veces} veces | cifrado {puerto in cifrados}")

claves = list(conteo.keys())
claves.sort()
print(claves)
print(f"Puertos distintos: {len(claves)} | Total observados: {len(observados)}")
