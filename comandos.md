## Linux: administración del sistema
```bash
apt install # descarga e instala programas desde los repositorios configurados en distribuciones Linux basadas en Debian
useradd -m -s /bin/bash ftptest # crea una cuenta nueva a nombre de "ftptest", su directorio personal (home) y le asigna Bash como shell predeterminada
passwd ftptest # establece o cambia la contraseña del usuario ftptest
id # muestra identidad de usuario, incluyendo identificador numérico (UID), su grupo actual (GID) y los grupos secundarios a los que pertenece 
systemctl start vsftpd # inicia el servicio FTP vsftpd en segundo plano
systemctl status vsftpd --no-pager # verifica si el servicio vsftpd está funcionando e imprime el resultado directo sin un visor
systemctl stop vsftpd # detiene de inmediato el servicio vsftpd
echo "texto" | sudo tee prueba.txt # escribe "texto" dentro de prueba.txt con permisos de root
chown ftptest:ftptest prueba.txt # cambia el propietario (owner) y el grupo de prueba.txt al usuario ftptest
unzip -P clave archivo.zip # descomprime un archivo ZIP protegido con contraseña (-P)
file # identifica el tipo real de un archivo
```
## Red
```bash
ip a # muestra todas las interfaces de red del sistema junto con sus direcciones IPv4/IPv6, máscaras, direcciones MAC y estados de conexión
ip route # muestra la tabla de rutas: por donde sale el tráfico según el destino
ip route | grep default # muestra el Default Gateway
ip neigh # muestra y administra la tabla de vecinos del kernel de Linux
arp -n # muestra la tabla ARP del sistema (más viejo y obsoleto)
ip neigh flush all # vacía la caché de vecinos de kernel de Linux
grep nameserver /etc/resolv.conf # IP del DNS
dig # consulta servidores DNS 
nslookup # consulta servidores DNS (mas simple y directo)
dig -v # muestra la versión instalada de dig
curl -s -o /dev/null http://example.com # hace una petición HTTP a example.com sin mostrar progreso ni contenido
ss -tlnp # lista todos los puertos TCP (t) que están abiertos y escuchando (l) conexiones entrantes, en carácter numérico (n) junto con el programa (p) que los está utilizando
curl -v # modo verbose; imprime en pantalla todo el diálogo que ocurre durante la conexión
arpspoof -i eth1 -t <objetivo> <host> # realiza un ataque de suplantación ARP para interceptar el tráfico de red entre dos dispositivos en una red local
dhclient -r <interfaz> # libera (release) la dirección IP que el cliente DHCP obtuvo para esa interfaz
dhclient -v <interfaz> # solicita una IP nueva al servidor DHCP en modo verbose: muestra el intercambio completo (DHCPDISCOVER, DHCPOFFER...)
resolvectl status # muestra el estado de la resolución DNS: qué servidores DNS usa cada interfaz, el dominio de búsqueda y si hay DNSSEC activo
```
### Firewall / OPNsense
```bash
Services -> Kea DHCP -> Kea DHCPv4 # permite configurar un servidor DHCPv4 para las interfaces
Firewall -> NAT -> Source NAT # lista reglas por las interfaces de salida
Firewall -> Rules -> LAN  # administra las reglas de filtrado aplicadas a la interfaz LAN (tráfico que entra al firewall desde la red local)
Firewall -> Log Files -> Live view # vista en tiempo real del registro del firewall (pf)
```

### Nmap
```bash
nmap IP # revisa los 1000 puertos más comunes y muestra el estado de cada uno
nmap IP -p- # escanea los 65535 puertos (todos)
nmap IP -sV # detecta la versión del servicio que corre en cada puerto abierto
nmap -oN [archivo] IP # guarda el resultado en un archivo en formato normal (legible)
nmap -sT IP # escaneo de conexión TCP vía handshake de tres pasos (SYN, SYN-ACK, ACK). No requiere permisos de root
nmap -sS IP # envía paquetes SYN para detectar puertos abiertos sin completar el handshake de tres vías (SYN, SYN-ACK, RST). Requiere permisos de root
```
## FTP
```bash
ftp localhost # abre un cliente FTP para intentar conectarse a la propia máquina
get prueba.txt # descarga el archivo prueba.txt desde el servidor remoto al equipo local
```
## Wireshark
### Wireshark y menus 
```bash
wireshark & # interesante, con el "&" puedo abrir wireshark en segundo plano y seguir utilizando la terminal
wireshark --version | head -1 # solo muestra la versión de wireshark
Statistics -> Capture File Properties # resumen de la captura 
Statistics -> Conversations -> TCP # muestra una fila por cada conexión distinta (cada combinación IP:puerto <-> IP:puerto)
Statistics -> Endpoints -> # estadísticas de cada equipo o participante detectado en una captura de red
click derecho en un paquete -> Follow -> TCP Stream/FTP Stream # abre la conversación completa de ese stream
```
### Wireshark (filtros)
```bash
udp.port == 53
ip.addr == 192.168.1.1
ip.addr == 192.168.204.0/24 # muestra todos los paquetes dentro de la subred [204]
tcp.port == 443
tcp.port == 80 
dns && ip.addr == 1.1.1.1 
!dns # muestra todos los paquetes que no son DNS 
tcp.flags.syn == 1 # muestra los paquetes con el flag SYN 
tcp.flags.syn == 1 && tcp.flags.ack == 0 # muestra paquetes con SYN activado y ACK desactivado
tcp.flags.syn == 1 && tcp.flags.ack == 1 # muestra paquetes con SYN y ACK activados
tcp.stream == N # muestra los paquetes del stream index N
dns.qry.name == "example.com" # muestra los paquetes DNS cuyo nombre es consultado es "example.com"
dns.qry.name contains "example" # paquetes DNS que podrían contener "example"
http
http.request
http.response
http.host contains "neverssl"
tls
tls.handshake.type == 1 # muestra los mensajes TLS Client Hello
tls.handshake.type == 2 # muestra los mensajes TLS Server Hello
tls.handshake.type == 11 # muestra los mensajes Certificate
tls.handshake.extensions_server_name == "www.kali.org" # muestra los Client Hello de ese servidor
tls.record.content_type 23 # muestra los registros TLS de tipo Application Data
http && tcp.port == 443 # muestra paquetes HTTP en el puerto 443
http.request && ip # peticiones HTTP sobre IPv4
http.request && dns
ftp
ftp-data # muestra el canal de datos de FTP (comandos y respuestas)
ftp.request.command == "" # comandos del cliente (PASS, USER...)
ftp.request.command == "RETR" # muestra los pedidos de descarga de archivos 
ftp.response.code == "" # codigos de respuesta del servidor (220, 230, 530...)
http.request.method == "GET"
http.responde.code == 200/404
http.user_agent contains "curl"
arp
```

## Python
### Entorno y ejecución
```python
python3 --version # solo muestra la versión de python3
which python3 # muestra donde se ubica el directorio de python3
python3 <archivo>.py # ejecuta un script de python3
python -m http.server 8080 # levanta un servidor web simple en la máquina local, que sirve por HTTP los archivos de la carpeta donde se ejecuta el comando mediante el puerto 8080
```
### Tipos y conversiones
```python
type(variable) # muestra de qué tipo es la variable
int(paquetes_txt) # convierte la cadena ["4911"] en el entero 4911 
str(puerto) # convierte el entero 53 en la cadena "53"
float("0.75") # convierte cadena (o un entero) en un número decimal
bool(0) # convierte un valor en True o False según su "veracidad" (truthness). Los valores vacíos ("", [], None) se los considera falsos
input("texto") # muestra el texto, espera que se escriba algo y lo devuelve como string
len(dominio) # devuelve un número entero con la cantidad de elementos o caracteres de un objeto
puerto == 80 or puerto == 443 # devuelve True si el puerto es 80 o 443
paquetes / duracion # divide dos números y devuelve un decimal
round(ratio, 2) # redondea a 2 decimales
```
### Strings 
```python
# Indexado y slicing
dominio[0] # devuelve el primer carácter
dominio[-1] # devuelve el último carácter
dominio[0:3] # devuelve los caracteres desde la posición 0 hasta la 2 (el 3 no se incluye) 
dominio[::-1] # devuelve el string invertido

# Métodos de str
dominio.upper() # devuelve el string en mayúsculas
dominio.lower() # devuelve el string en minúsculas
dominio.count(".") # devuelve cuántas veces aparece "." en el string
dominio.find("kali") # devuelve la posición donde empieza "kali" (-1 si no está)
dominio.replace("www.", "") # devuelve el string con "www." reemplazado por nada
dominio.split(".") # devuelve una lista con las partes separadas por "."
f"Dominio: {dominio}" #  arma un string insertando el valor de la variable dominio
linea.strip() # quita los espacios y saltos de línea del principio y del final. Se usa para limpiar cada línea leída
```
### Listas
```python
puertos = [80, 443] # los corchetes definen una lista; acá, "puertos" de dos enteros (int)
puertos.append(53) # añade el entero 53 a la lista "puertos"
puertos.remove(443) # borra el entero 443 de la lista "puertos"
puertos.sort() # ordena la lista de menor a mayor y la modifica (devuelve None)
puertos.sort(reverse=True) # ordena la lista de mayor a menor y la modifica (devuelve None)
```
### Diccionarios
```python
servicios = {21: 'FTP', 22: 'SSH', 80: 'HTTP'} # crea un diccionario con pares clave:valor
print(servicios[21]) # devuelve el valor de la clave 21 ('FTP'); si la clave no existe, lanza KeyError
servicios[53] = "DNS" # agrega la clave 53 al valor "DNS" (si la clave ya existía, reemplaza su valor)
servicios.get(80) # devuelve el valor de la clave 80; si no existe, devuelve None en vez de error
servicios.keys() # devuelve las claves del diccionario (21, 22, 80)
servicios.values() # devuelve los valores del diccionario (FTP, SSH, HTTP)
servicios.items() # devuelve los pares [(21, 'FTP'), (22 'SSH'), (80: 'HTTP')] 
conteo = {} # diccionario vacío que se usa como contador
conteo[p] = conteo.get(p, 0) + 1 # suma 1 al contador de p; si p no estaba, arranca desde 0
```
### Bucles
```python
for # inicia el bucle; indica "para cada elemento..."
in # separa el nombre de la variable de la colección que se recorre
continue # salta el resto de la vuelta actual de un bucle y pasa directamente a la siguiente
for p in puertos: # recorre la lista: en cada vuelta, p toma el valor del siguiente puerto
    print(p) # el bloque indentado (3 espacios) se repite en cada vuelta
for puerto, nombre in servicios.items(): # en cada vuelta, puerto y nombre toman el par clave-valor de "servicios"
    print(f"{puerto} -> {nombre}") # si por ejemplo 21: 'FTP' -> el print dará como resultado 21 FTP
for i in range(5): # repite 5 veces con i = 0, 1, 2, 3, 4
for i in range(2, 6): # i = 2, 3, 4, 5 (empieza en 2, el 6 no se incluye)
for i in range(0, 10, 3): # i = 0, 3, 6, 9 (de a 3, el 10 no se incluye)
for i in range(len(servicios)): # i = 0, 1, 2... hasta la cantidad de elementos
```
### Condicionales
```python
if puerto == 80: # ejecuta su bloque solo si la condición es verdadera
elif puerto == 443: # se evalúa solo si las condiciones anteriores fueron falsas; permite encadenar más casos
else: # se ejecuta si ninguna de las condiciones anteriores se cumplió. No lleva condición
#-- condicionales anidados --#
if puerto == 22: # if externo: se evalua primero
   if intentos > 5: # if anidado: solo se evalúa si el externo fue True
      print("posible fuerza bruta en SSH")
#----------------------------#
```
### Operadores lógicos
```python
puerto > 100 and puerto < 1000 # True solo si las dos condiciones son verdaderas
puerto == 80 or puerto == 443 # True si al menos una condición es verdadera
not puerto == 21 # True si puerto no es 21
8080 not in puertos_permitidos # True si 8080 NO está en la colección
```
### Funciones
```python
def nombre-de-la-función(parametros): # define una función; los parámetros son una variable local, todavía no tienen un valor concreto porque la función no se ejecutó (puede ser ninguna ())
    return parametros # termina la función y devuelve la variable local a quien la llamó (sin return, devuelve None)
#---# Ejemplo
def doble(numero): # define la función "doble" con la variable "numero"
    return numero * 2 #  multiplica el valor que contiene la variable "numero" por 2 y entrega el resultado a quien llamó la función (doble)
resultado = doble(21) # llama a la función doble con el argumento 21 en "numero"; resultado vale 42 (21 * 2)
#---# 
def f(parametro=valor): # valor por defecto; se usa si al llamar no se le asigna un argumento (va después de los parámetros sin valor por defecto)
#---# Ejemplo
def saludar(nombre="Usuario"): # define la función saludar con la variable local "nombre", y "Usuario" como valor por defecto
    return f"Hola, {nombre}" # al invocar "saludar", devolverá por defecto "Hola, {nombre}" solo si no se le proporciona un valor al parámetro
print(saludar()) # al no proporcionar un valor al parámetro, mostrara el valor devuelto por defecto: Hola, Usuario
print(saludar(JohnDoe)) # parámetro proporcionado a "saludar", resultado: "Hola, JohnDoe"
#---#
def f(a, b): # recibe dos parámetros (a y b) 
    return a, b # devuelve ambos valores 
#---# Ejemplo
def coordenadas(x, y)
    return x, y
resultado = coordenadas(10, 20) # almacena los valores 10 y 20 en cada parámetro de izquierda a derecha (x=10, y=20)
print(resultado) # el resultado está en paréntesis "(10, 20)" ya que python devuelve ambos valores asignados en una tupla
#---# 
```
### Archivos
```python
open(notas.txt, 'w') # abre el archivo para escribir; lo crea si no existe y lo vacía si ya existe
open(notas.txt, 'r') # abre el archivo para leer (modo por defecto); si no existe, lanza FileNotFoundError
open(notas.txt, 'a') # abre en modo append. Escribe al final sin borrar lo que ya había; si el archivo no existe, lo crea
with open(notas.txt, 'r') as f: # abre el archivo y lo cierra solo al terminar el bloque indentado 
     contenido = f.read() # guarda todo el contenido de notas.txt en la variable "contenido"
with open(notas.txt, 'w') as f: 
     f.write('Primera linea\n') # escribe una string en el archivo y agrega un salto de línea (no lo hace sólo)
f.readlines() # devuelve todas las líneas como una lista de strings, y cada una conserva su "\n" al final
```
### Manejo de errores (error handling)
```python
try: # inicia el bloque con el código que podría fallar
except FileNotFoundError: # se ejecuta si el try falló porque el archivo no existe
except ValueError: # se ejecuta si el try falló por un valsor inválido, por ejemplo int('hola')
except IndexError: # se ejecuta si se intenta acceder a un índice inexistente de una lista o string
else: # se ejecuta solo si el try no lanzó ningún error
finally: # se ejecuta siempre, haya habido error o no (útil para limpiar o cerrar cosas) 
```

## Git
```bash
git pull  
git status
git add 
git diff --staged
git commit -m "mensaje"
git push
git log --oneline -3
```
