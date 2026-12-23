def nombre_servicio(puerto):
    servicios = {21: 'FTP', 22: 'SSH', 25: 'SMTP', 53: 'DNS', 80: 'HTTP', 443: 'HTTPS', 8080: 'HTTPS alternativo'}
    return servicios.get(puerto, "desconocido")

print(nombre_servicio(22))
print(nombre_servicio(9999))

puerto = int(input("Puerto: "))
nombre = nombre_servicio(puerto)
print(f"El puerto {puerto} corresponde a {nombre}")


