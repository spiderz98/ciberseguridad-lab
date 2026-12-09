dominio = "example.com" 
partes = dominio.split(".")
subdominio = partes[0]
nombre = partes [1]
tld = partes [2]

print(f"Dominio: {dominio}")
print(f"Subdominio: {subdominio}")
print(f"Nombre: {nombre}")
print(f"TLD: {tld}")
print(f"Cantidad de partes: {len(partes)}")

