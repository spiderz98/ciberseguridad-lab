with open('notas2.txt', 'a') as f: 
    f.write('Primera nota\n')

with open('notas2.txt', 'a') as f:
    f.write('Segunda nota\n')
    f.write('Tercera nota\n')

with open('notas2.txt', 'r') as f:
    lineas = f.readlines()

print(lineas)
print(len(lineas))

for linea in lineas:
    print(linea)

for linea in lineas:
    print(linea.strip())
