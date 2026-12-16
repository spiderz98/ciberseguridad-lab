puertos = {21: "FTP", 80: "HTTP", 443: "HTTPS"}

puertos[8080] = "HTTP alternativo"
puertos[53] = "DNS"
print(puertos)

consulta = int(input("Puerto: "))
print(puertos.get(consulta, "no está en el diccionario"))
print(consulta in puertos)
