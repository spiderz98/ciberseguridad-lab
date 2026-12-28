with open('notas.txt', 'w') as f:
    f.write("Primera linea\n")
    f.write("Segunda linea\n")

with open('notas.txt', 'r') as f:
    contenido = f.read()
    print(contenido)
    print(type(contenido))

with open('notas.txt', 'w') as f:
    f.write("Se sobrescribio todo\n")

with open('notas.txt', 'r') as f:
    print(f.read())
