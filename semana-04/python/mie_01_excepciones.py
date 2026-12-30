try:
    with open("no_existe.txt", 'r') as f:
        contenido = f.read()
except FileNotFoundError:
    print('El archivo no existe')
else:
    print(contenido)
finally:
    print('Intento de lectura terminado')

try:
    puerto = int('abc')
except ValueError:
    print('Eso no es un número')
else:
    print(puerto)
finally:
    print('Intento de conversión terminado')

try:
    puerto = int('443')
except ValueError:
    print('Eso no es un número')
else:
    print('Puerto válido:', puerto)
finally:
    print('Intento de conversión terminado')
