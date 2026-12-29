nota = input("Escribe una nota: ")

with open("mis_notas.txt", 'a') as f:
    f.write(nota + "\n")

print('Notas guardadas hasta ahora:')
with open('mis_notas.txt', 'r') as f:
    for linea in f.readlines():
        print("-", linea.strip())
