puertos = {21: 'FTP', 80: 'HTTP', 443: 'HTTPS', 8080: 'HTTP alternativo', 53: 'DNS'}
puertos[25] = 'SMTP'

for puerto, servicio in puertos.items():
    print(f"El puerto {puerto} corresponde a {servicio}") 

contador = 0 
for puerto in puertos:
    contador = contador + 1
print(f"Total de servicios: {contador}")

for i in range(3):
    print(f"Iteración {i}: puerto {list(puertos.keys())[i]}")

