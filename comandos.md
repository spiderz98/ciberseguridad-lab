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
!dns # muestra todos los paquetes que no son DNS y oculta los DNS.
```

## Red
```bash
ip a 
ip route | grep default # Default Gateway
grep nameserver /etc/resolv.conf # IP del DNS
dig # consulta servidores DNS 
nslookup # consulta servidores DNS (mas simple y directo)
dig -v # muestra la versión instalada de dig
```


## Python
```bash
python3 --version # solo muestra la versión de python3
which python3 # muestra donde se ubica el directorio de python3
python3 <archivo>.py # ejecuta un script de python3
type(variable) # muestra de que tipo es la variable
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
