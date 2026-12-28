servicios = {21: 'FTP', 22: 'SSH', 25: 'SMTP', 53: 'DNS', 80: 'HTTP', 443: 'HTTPS', 8080: 'HTTP alternativo'}

with open('puertos.txt', 'w') as f:
    for puerto, nombre in servicios.items():
        f.write(f"{puerto}:{nombre}\n")

with open('puertos.txt', 'r') as f:
    contenido = f.read()
print(contenido)

with open('puertos.txt', 'r') as f:
    lineas = f.read().split("\n")
print(lineas)
print(len(lineas))
