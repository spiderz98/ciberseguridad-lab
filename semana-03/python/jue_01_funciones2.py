def es_bajo(puerto, limite=1024):
    return puerto < limite

print(es_bajo(80))
print(es_bajo(2000))
print(es_bajo(2000, limite=3000))

def nombre_servicio(puerto):
    servicios = {21: 'FTP', 22: 'SSH', 80: 'HTTP', 443: 'HTTPS'}
    return servicios.get(puerto, "desconocido")

def describir_puerto(puerto):
    nombre = nombre_servicio(puerto)
    bajo = es_bajo(puerto)
    return nombre, bajo

resultado = describir_puerto(443)
print(resultado)
print(type(resultado))

nombre, bajo = describir_puerto(8080)
print(nombre, bajo)

