puerto = int(input("Puerto: "))

if puerto == 21:
    print("Conocido: FTP")
elif puerto == 22:
    print("Conocido: SSH")
elif puerto == 80:
    print("Conocido: HTTP")
elif puerto == 443:
    print("Conocido: HTTPS")
else: 
    print(f"El puerto {puerto} no es conocido")
