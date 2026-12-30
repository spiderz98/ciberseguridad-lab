nombre = input('Nombre del archivo a leer: ')

try:
    with open(nombre, 'r') as f:
        contenido = f.read()
except FileNotFoundError:
    print(f'No encontré el archivo "{nombre}"')
else:
    print("Contenido:")
    print(contenido)
finally:
    print('Fin del programa')
