def clasificar(protocolo, puerto, accion):
    if accion == 'pass':
        return f"{protocolo} {puerto}: PERMITE"
    else:
        return f"{protocolo} {puerto}: BLOQUEA"

try: 
    with open('reglas.txt', 'r') as f:
        lineas = f.readlines()
except FileNotFoundError:
    print('No se encontró el archivo de reglas')
else:
    resultados = []
    for linea in lineas:
        linea = linea.strip()
        if linea == "":
            continue
        partes = linea.split(' ')
        try:
            protocolo = partes[0]
            puerto = partes[1]
            accion = partes[2]
        except IndexError:
            print(f'Linea invalida, se omite: {linea}')
            continue
        resultados.append(clasificar(protocolo, puerto, accion))

    for r in resultados:
        print(r)

    with open('verificado.txt', 'w') as f:
        for r in resultados:
            f.write(r + '\n')

finally:
    print('Verificación terminada')
