dominio = "www.kali.org"

# indexado
print(dominio[0])
print(dominio[-1])
print(dominio[4])

# slicing
print(dominio[0:3])
print(dominio[4:])
print(dominio[-3:])
print(dominio[::-1])

# métodos
print(dominio.upper())
print(dominio.lower())
print(len(dominio))
print(dominio.count("."))
print(dominio.find("kali"))
print(dominio.replace("www.", ""))

# split
partes = dominio.split(".")
print(partes)
print(len(partes))
print(type(partes))

# f-strings
print(f"Dominio: {dominio}")
print(f"Partes: {len(partes)}")


