# a medida que los scripts van aumentando la complejidad y la lógica no se explica a si misma, voy a empezar a explicar el funcionamiento del script a partir de hoy (24/12/26)

def nombre_servicio(puerto): 
    servicios = {21: 'FTP', 22: 'SSH', 25: 'SMTP', 53: 'DNS', 80: 'HTTP', 443: 'HTTPS', 8080: 'HTTP alternativo'} 
    return servicios.get(puerto, None) 

# se define la función "nombre_servicio" cuyo parámetro es "puerto"
# se crea un diccionario de claves númericas y valores string
# return devuelve el resultado de la operación y busca el puerto recibido como parámetro dentro del diccionario. Si encuentra una coincidencia, devuelve el servicio asociado; de lo contrario, devuelve None

def filtrar_conocidos(lista_puertos):
    conocidos = []
    for p in lista_puertos:
        nombre = nombre_servicio(p)
        if nombre is not None:
            conocidos.append((p, nombre))
    return conocidos                 

# definida la función "filtrar_conocidos" con el parámetro "lista_puertos", se crea una lista de "conocidos" vacía, que el bucle for p in lista_puertos se encargará de llenar
# el bucle itera sobre lista "lista_puertos". Por cada puerto, llama a nombre_servicio(p) para consultar el diccionario
# se llama a la función "nombre_servicio" pasando "p" como argumento y el resultado devuelto se almacena en la variable "nombre"
# si "nombre" contiene un valor (no es None), significa que el puerto está registrado en el diccionario de servicios
# append() agrega a la lista "conocidos" una fila con el número de puerto y el nombre del servicio correspondiente
# return devuelve la lista con todos los puertos reconocidos

detectados = [21, 22, 8080]
resultado = filtrar_conocidos(detectados)
print(resultado) 

# se crea la lista de "detectados"
# se llama a la función "filtrar_conocidos" y se le pasa la lista "detectados" como argumento. El resultado devuelto por la función se almacena en "resultado"
# el resultado imprime en pantalla puertos detectados que efectivamente están registrados y con sus respectivos servicios: 21: FTP, 22: SSH 8080: HTTP alternativo

for puerto, nombre in resultado:
          print(f"{puerto}: {nombre}")

# por cada puerto y nombre en "resultado", imprime en pantalla su clave {puerto} y valor {nombre}

# feliz navidad xoxo
