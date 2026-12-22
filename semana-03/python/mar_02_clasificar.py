servicios = {21: 'FTP', 22: 'SSH', 25: 'SMTP', 53: 'DNS', 80: 'HTTP', 443: 'HTTPS', 8080: 'HTTP alternativo'}
cifrados = [22, 443]

for puerto, nombre in servicios.items():
    if puerto in cifrados:
        print(f"{puerto} {nombre}: cifrado")
    else: 
        print(f"{puerto} {nombre}: texto plano")

consulta = int(input("Puerto: "))
if consulta in servicios:
    if consulta in cifrados:
        print("cifrado")
    else:
        print("texto plano")
else: 
    print("no está en el diccionario")
