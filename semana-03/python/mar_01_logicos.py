puerto = 8080
activo = False

print(puerto == 80 or puerto == 443) 
print(puerto > 0 and puerto < 1024)
print(not activo)
print(puerto in [21, 80])
print(puerto not in [21, 80])

if activo: 
    if puerto < 1024:
        if puerto in [22, 443]:
            print("bajo y cifrado")
        else:
            print("bajo y en texto plano")
    else:
        print("alto")
else:
    print("inactivo")
