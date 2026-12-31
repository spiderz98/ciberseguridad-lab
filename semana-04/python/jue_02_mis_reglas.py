mis_reglas = [
   ('TCP', 80, 'pass'),
   ('TCP', 443, 'pass'),
   ('UDP', 53, 'pass'),
   ('TCP', 21, 'block'),
   ('TCP', 22, 'block')
]

for protocolo, puerto, accion in mis_reglas:
    if accion == 'pass':
     print(f'{protocolo} {puerto}: permitido')
    else:
     print(f'{protocolo} {puerto}: bloqueado')
