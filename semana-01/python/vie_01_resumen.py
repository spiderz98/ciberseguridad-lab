dominio = input("Dominio: ")
ip = input("IP destinto: ")
puerto_txt = input("Puerto: ")
paquetes_txt = input("Paquetes capturados: ")
duracion_txt = input("Duración en segundos: ")

puerto = int(puerto_txt)
paquetes = int(paquetes_txt)
duracion = float(duracion_txt)
es_web = puerto == 80 or puerto == 443
partes = dominio.split(".")
tld = partes[-1]
ratio = paquetes / duracion

print(f"Dominio: {dominio.upper()} (TLD: {tld})")
print(f"IP: {ip} | Puerto: {puerto} | Web: {es_web}")
print(f"Paquetes: {paquetes} en {duracion} s")
print(f"Paquetes por segundo: {round(ratio, 2)}")
print(type(puerto), type(duracion), type(es_web))

