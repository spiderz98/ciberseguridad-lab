servicios = {21: 'FTP', 22: 'SSH', 80: 'HTTP', 443: 'HTTPS'}

for puerto, nombre in servicios.items():
    print(puerto, nombre)

for puerto in servicios:
    print(puerto)

for nombre in servicios.values():
    print(nombre)

for i in range(5):
    print(i)

for i in range(2, 6): 
    print(i)

for i in range(0, 10, 3):
    print(i)

for i in range(len(servicios)):
    print(i)



