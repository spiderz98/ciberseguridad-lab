entrada = input("Ingresá un dominio o una IP: ")
partes = entrada.split(".")

print(f"Ingresaste: {entrada}")
print(f"Caracteres: {len(entrada)}")
print(f"Partes separadas por punto: {len(partes)}")
print(f"Primera parte: {partes[0]}")
print(f"Última parte: {partes[-1]}")
print(f"En mayúsculas: {entrada.upper()}")

