try:
    with open('reglas.txt', 'r') as f:
        lineas = f.readlines()
except FileNotFoundError:
    print('No se encontró el archivo de reglas')
else:
    permitidas = []
    bloqueadas = []
    for linea in lineas:
        linea = linea.strip()
        partes = linea.split(' ')
        protocolo = partes[0]
        puerto = partes[1]
        accion = partes[2]
        if accion == 'pass':
            permitidas.append(f'{protocolo} {puerto}')
        else:
            bloqueadas.append(f'{protocolo} {puerto}')
    print('Permitidas:')
    for r in permitidas:
        print("-", r)

    print('Bloqueadas:')
    for r in bloqueadas:
        print("-", r)

    with open('resultado.txt', 'w') as f:
        f.write('PERMITIDAS\n')
        for r in permitidas:
            f.write(r + '\n')
        f.write('BLOQUEADAS\n')
        for r in bloqueadas:
            f.write(r + '\n')
finally:
    print('Procesamiento terminado')




