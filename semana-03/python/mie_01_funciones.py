def saludar():
    print("Hola")

def es_bajo(puerto):
    print(puerto < 1024)

def doble(numero):
    return numero * 2

def es_conocido(puerto):
    conocidos = [21, 22, 80, 443]
    return puerto in conocidos

saludar()
es_bajo(80)
es_bajo(8080)

resultado = doble(21)
print(resultado)
print(doble(443))

print(es_conocido(80))
print(es_conocido(8080))
