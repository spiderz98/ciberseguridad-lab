## Wireshark 
```bash
wireshark & # interesante, con el "&" puedo abrir wireshark en segundo plano y seguir utilizando la terminal.
- wireshark --version | head -1 # solo muestra la versión de wireshark
```
## Wireshark (filtros)
```bash
port 53
host DNS
udp.port == 53
ip.addr == IP_VM
tcp.port == 443
tcp.port == 80 
dns && ip.addr == DNS
!dns # muestra todos los paquetes que no son DNS y oculta los DNS
tcp.flags.syn == 1 # muestra los paquetes con el flag SYN activado
tcp.flags.syn == 1 && tcp.flags.ack == 0 # muestra paquetes con SYN activado y ACK desactivado
tcp.flags.syn == 1 && tcp.flags.ack == 1 # los dos activados
tcp.stream == N # muestra los paquetes del stream index N
dns.qry.name == "example.com" # muestra los paquetes DNS cuyo nombre es consultado es "example.com"
```

## Red
```bash
ip a 
ip route | grep default # Default Gateway
grep nameserver /etc/resolv.conf # IP del DNS
dig # consulta servidores DNS 
nslookup # consulta servidores DNS (mas simple y directo)
dig -v # muestra la versión instalada de dig
curl -s -o /dev/null http://example.com # hace una petición HTTP a example.com sin mostrar progreso ni contenido
```


## Python
```bash
python3 --version # solo muestra la versión de python3
which python3 # muestra donde se ubica el directorio de python3
python3 <archivo>.py # ejecuta un script de python3
type(variable) # muestra de que tipo es la variable
int(paquetes_txt) # convierte el texto ["4911"] en el entero 4911 
str(puerto) # convierte el entero 53 en el texto "53"
float("0.75") # convierte texto (o un entero) en un número decimal
bool(0) # convierte un valor en True o False según su "veracidad" (truthness). Los valores vacíos ("", [], None) se los considera falsos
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
