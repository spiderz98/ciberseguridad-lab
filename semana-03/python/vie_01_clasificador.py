def nombre_servicio(puerto):
    servicios = {21: 'FTP', 22: 'SSH', 25: 'SMTP', 53: 'DNS', 80: 'HTTP', 443: 'HTTPS', 8080: 'HTTP alternativo'}
    return servicios.get(puerto, "desconocido")

# definimos la función "nombre_servicio" cuyo parámetro es (puerto)
# creado el diccionario "servicios" con 7 puertos y sus respectivos pares clave-valor, utilizamos servicio.get(puerto, "desconocido") para buscar el valor asociado a la clave que recibimos mediante (puerto)
# si encuentra la clave, devuelve su valor asociado. Si no la encuentra, devuelve "desconocido"
# por ejemplo:
# print(nombre_servicio(21)) -> puerto = 21 -> servicios.get(puerto, "desconocido") -> 21 -> 'FTP'
# print(nombre_servicio(6543)) -> puerto = 6543 -> servicios.get(puerto, "desconocido") -> 6543 -> 'desconocido'


def es_cifrado(puerto): # definimos la función es_cifrado", parámetro "puerto"
    return puerto in [22, 443] 
    # comprobamos si el valor recibido está presente en la lista [22, 443]
    # si está presente, devuelve True. Si no está presente, devuelve False

def clasificar(puerto): # definmos la función "clasificar", cuyo parámetro es "puerto"
    nombre = nombre_servicio(puerto) # ejecutamos la función "nombre_servicio" y almacenamos su resultado en "nombre"
    if nombre == "desconocido": # condición: si "nombre" es igual a desconocido":
        return nombre, None # devolvemos "desconocido" y None (ausencia de valor)
    cifrado = es_cifrado(puerto) # si el servicio es conocido, ejecutamos la función "es_cifrado" y almacenamos su resultado en "cifrado"
    return nombre, cifrado # devolvemos el nombre del servicio y el resultado de la comprobación de cifrado (True o False)

detectados = [21, 22, 8080]

for puerto in detectados: # recorremos la lista "detectados" mediante el bucle for y la variable "puerto" toma el valor de cada elemento
    nombre, cifrado = clasificar(puerto) # ejecutamos la función "clasificar" con cada puerto y desempaquetamos sus dos resultados en las variables "nombre", "cifrado"
    if cifrado is None: # si "cifrado" es None, el puerto no está registrado
       print(f"{puerto}: {nombre}") # imprimimos el puerto y el nombre del servicio (desconocido)
    elif cifrado: # si "cifrado" es True, el puerto está registrado y es cifrado
       print(f"{puerto}: {nombre} (cifrado)") # imprimimos el puerto, el servicio y la indicación (cifrado)
    else: # si ninguna de las condiciones anteriores se cumple, "cifrado" es False
       print(f"{puerto}: {nombre} (texto plano)") # imprimimos el puerto, el servicio e indicación (texto plano)

