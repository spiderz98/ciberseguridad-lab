servicios = {21: "FTP", 22: "SSH", 80: "HTTP", 443: "HTTPS"}

print(servicios)
print(servicios[21])
print(servicios.get(80))
print(servicios.get(8080))
print(servicios.get(8080, "desconocido"))

print(servicios.keys())
print(servicios.values())
print(servicios.items())
print(len(servicios))
print(list(servicios.keys()))

servicios[8080] = "HTTP alternativo"
servicios[22] = "SSH (cifrado)"
print(servicios)
print(21 in servicios)
print(25 in servicios)

print(servicios[25])
