## Lunes
### Mañana (Nmap: introducción)
- Versión Nmap 7.98 | Interfaz `eth0 10.0.2.15`
- `lo` Puertos abiertos (0) | `Not shown: 1000 closed tcp ports (reset)` | Tiempo total 0.07 segundos
#### Levantando servicios 
- ftp, ssh, http-proxy (active)
- `lo` 21/tcp open ftp | 22/tcp open ssh | 8080/tcp open http-proxy
- `lo` 80/tcp closed http | 443/tcp closed https
- `lo` -p- `65532 closed tcp ports (reset)` | Diferencias de escanear `lo` y `eth0`: lo/997 **closed** tcp ports (reset) | eth0/997 **filtered** tcp ports (no-response)
- Versiones de los servicios: ftp `vsftpd 3.0.5` | ssh `OpenSSH 10.2p1 Debian 3 (protocol 2.0)` | http `SimpleHTTPServer 0.6 (Python 3.13.11)` | Service Info: `OSs: Unix, Linux; CPE: cpe:/o:linux:linux_kernel`
- Tiempo de escaneo con -sV: 7.38 segundos | Sin -sV: 0.74 segundos

### Tarde (Python: condicionales)
- `lun_01_condicionales.py`: Salidas
  - puerto = 80 | HTTP | no es 443 | puerto bajo | HTTP | True True False 
  - puerto = 21 | no es 443 | puerto bajo | FTP | False True False
  - puerto = 443 | puerto bajo | otro | True False True
  - puerto = 8080 | no es 443 | puerto alto | otro | True False True
- `lun_02_puerto_conocido.py`: Salidas
  - 21 "Conocido: FTP" | 22 "Conocido: SSH" | 80 "Conocido: HTTP" | 443 "Conocido: HTTPS"
  - 8080 "No es conocido"
  - abc, error: `ValueError: invalid literal for int() with base 10: 'abc'`
## Martes
### Mañana (Wireshark y Nmap)
- `mar-nmap-connect.pcapng`: Packets 2006 | Length 196996 bytes | Elapsed 00:00:00 | Nmap puertos: 21 ftp, 22 ssh, 8080 http-proxy
  - Displayed syn=1/ack=0 (1000) | syn=1/ack=1 (3) | reset=1 (1000) | reset=1/ack=1 (1000)
  - 21/tcp open Src 127.0.0.1 / Dst 127.0.0.1 | 48404 -> 21 [SYN] / 21 -> 48404 [SYN, ACK] / 48404 -> 21 [ACK] / 48404 -> 21 [RST, ACK]
  - 23/tcp closed Src 127.0.0.1 / Dst 127.0.0.1 | 52420 -> 23 [SYN] / 23 -> 52420 [RST, ACK]
  - Conversations TCP (1000) | 21 22 8080 (4 paquetes) | Paquetes por conversación típica (2 paquetes)
- `mar-nmap-syn.pcapng`: Packets 2003 | Length 180612 bytes | Elapsed 00:00:00 | Nmap puertos: 21 ftp, 22 ssh, 8080 http-proxy
  - Displayed syn=1/ack=0 (1000) | syn=1/ack=1 (3) | reset=1 (1000) | reset=1/ack=1 (997)
  - 21/tcp open Src 127.0.0.1 / Dst 127.0.0.1 | 53441 -> 21 [SYN] / 21 -> 53441 [SYN, ACK] / 53441 -> 21 [RST]
  - 23/tcp closed Src 127.0.0.1 / Dst 127.0.0.1 | 53441 -> 23 [SYN] / 23 -> 53441 [RST, ACK] 
  - Conversations TCP (1000) | 21 22 8080 (3 paquetes) | Paquetes por conversación típica (2 paquetes)
- Diferencias captura A y B en el puerto 21: 
  - A: `SYN -> SYN, ACK -> ACK -> RST, ACK`
  - B: `SYN -> SYN, ACK -> RST`
- Señales por las que puedo deducir que las dos capturas son escaneos: 
  - El envío deliberado a los primeros 1024 puertos. 
  - En la captura A, la prueba de un TCP scan (SYN, SYN/ACK y ACK) y en la captura B un escaneo "sigiloso" (SYN -> SYN/ACK -> RST). 
  - La duración de la captura (menos de 1 segundo) muestra que fue una ráfaga temporal.

### Tarde (Python: condicionales II)
- `mar_01_logicos.py`: Salidas
  - puerto = 443 / Activo: or 443 True | > 0 and < 1024 True | not activo False | in 21, 80 False | not in 21, 80 True | if anidado `bajo y cifrado` 
  - puerto = 80 / Activo: or 80 True | > 0 and < 1024 True | not activo false | in 21, 80 True | not in 21, 80 False | if anidado, else `bajo y en texto plano`
  - puerto = 8080 / Inactivo: or 80/443 False | > 0 and < 1024 False | not activo True | inm 21, 80 False | not in 21, 80 True | if anidado, else `inactivo`
- `mar_02_clasificar.py`: Salidas
  - Clasificación del primer bucle: 21, 25, 53, 80, 8080 `texto plano` | 22, 443 `cifrado`
  - input 22 `cifrado`
  - input 80 `texto plano`
  - input 9999 `no está en el diccionario`
## Miércoles 
### Mañana (ARP y ARP Spoofing)
- **Red Interna**: kali `eth1 10.10.10.10/24` | ubuntu server `enp0s8 10.10.10.20/24` | ip neigh: sin entradas en las dos interfaces
- arp 10.10.10.10 -> 10.10.10.20, `mie-arp-normal.pcapng`:
  - arp (4) | No. 2 `who has 10.10.10.20?` | No. 3 `10.10.10.20 is at 08:00:27:d3:81:7c`
  - Sender MAC address PCSystemtec_27:03:3e Sender IP address 10.10.10.10 | Target MAC address: 00:00:00_00:00:00 Target IP address 10.10.10.20 
  - arp para ICMP (2)
- arp sppof, `mie-arp-spoof.pcapng`:
  - arp (15) | `is at 10.10.10.10` (15) 
  - MAC informada `08:00:27:27:03:3e` | MAC real eth1 `08:00:27:27:03:3e` 
  - MAC asociada a 10.10.10.10 en ubuntu: `10.10.10.10 dev enp0s8 lladdr 08:00:27:27:03:3e`

### Tarde (Python: funciones)
- `mie_01_funciones.py`: Salidas
  - saludar Hola | es_bajo(80) True | es_bajo(8080) False | doble(21) 42 | doble(443) 886 | es_conocido(80) True | es_conocido(8080) False
  - Diferencia entre es_bajo(80) [print] y doble/es_conocido [return]: `print` solo muestra; la función devuelve None, mientras que `return` devuelve un valor al que llamó la función, y ese valor se puede reutilizar. 
- `mie_02_nombre_servicios.py`: Salidas
  - nombre_servicio(22) SSH | nombre_servicio(9999) desconocido
  - input: 21 FTP | 22 SSH | 9999 desconocido 
  - input, Nmap lunes: 80 HTTP
## Jueves
### Mañana (Pcap de malware-traffic-analysis.net)
- Pcap malicioso: 1 PCAP, 3 HOSTS, AND 1 EXPLOIT KIT (EK), 2014/12/15 | `2014-12-15-traffic-analysis-exercise.pcap`
- Packets 7074 | Elapsed 00:02:50 | Length 5073018 bytes | Primer paquete 14:09:25 | Último paquete 14:12:16
- IPv4 Endpoints: 
  - Top 5: 1. 192.168.204.146 (2,496 paquetes) | 2. 192.168.204.137 (2,297 paquetes) | 3. 192.168.204.139 (2,262 paquetes) | 4. 213.186.33.19 (1,880 paquetes) | 5. 50.57.227.160 (1,375 paquetes)
- Conversations: 
  - IPv4, top 3: 1. 192.168.204.137 <-> 213.186.33.19 (2 MB) | 2. 192.168.204.139 <-> 50.57.227.160 (1 MB) | 3. 192.168.204.146 <-> 74.125.232.26 (352 kB)
  - TCP, top 3: 1. 192.168.204.137 <-> 213.186.33.19 stream index 114 (361 kB) | 2. 192.168.204.137 <-> 213.186.33.19 stream index 108 (355 kB) | 3. 192.168.204.139 <-> 50.57.227.160 stream index 165 (339 kB)
  - 3 IPs víctimas [`192.168.204.137, 192.168.204.139, 192.168.204.146`] | Displayed `ip.addr == 192.168.204.0/24` (7069)
- Protocol Hierarchy top 5: 
  - IPv4, 100% (7069)
  - TCP, 95.8% (6772)
  - HTTP, 6.4% (454)
  - UDP, 3.5% (244)
  - TLS, 2.7% (188)
- Consultas DNS (87) | 5 hosts más consultados: 
  - ROCKETMAN (12)
  - dns.msftncsi.com (12)
  - WORKSTATION6 (10)
  - MYHUMPS-PC (8)
  - `_apple-mobdev._tcp.local,4c9a0584._sub._apple-mobdev2._tcp.local,_sleep-proxy._udp.local` MULTICAST (4) 
- DNS sospechosos: 
  - 965da0c6cdb44e29aedf8546884b509b7268912a.malware.hash.cymru.com | No es sospechoso, sino que es un indicio de una posible investigación de malware. DNS no pudo resolver su dominio: `No such name TXT`
  - epzqy.iphaeba.eu, nombre con aspecto de generado automáticamente (posible DGA). Consultado por 192.168.204.138, resuelto a 168.235.69.248. Paquetes en conversación: (200)
 ### Tarde (Python: funciones II)
- `jue_01_funciones2.py`: Salidas
  - es_bajo(80) True | es_bajo(2000) False | es_bajo(2000, limite=3000) True
  - resultado 'HTTPS', True | nombre, bajo `desconocido False`
  - type(resultado) `tuple`
- `jue_02_filtrar_puertos.py`: Salidas
  - detectados[22, 80, 9999, 443, 3306, 21] -> 22 SSH, 80 HTTP, 443 HTTPS, 21 FTP
  - detectados-nmap-del-lunes[21, 22, 8080] -> 21 FTP, 22 SSH, 8080 HTTP alternativo
## Viernes
### Mañana (Repaso en la VM de ubuntu)
- `vie-repaso-ubuntu.pcapng`: Packets 85 | Elapsed 00:01:26 | Length 28844 bytes
  - Handshake TCP HTTP: No. 58 10.10.10.10 / 39470 -> 80 [SYN] | No. 59 10.10.10.20 / 80 -> 39470 [SYN, ACK] | No. 60 10.10.10.10 / 39470 -> 80 [ACK] 
  - login FTP: No. 10 `Request: USER ****` | No. 14 `Request: PASS ****`
  - código login: No. 16 `Response: 230 Login succesful.`
  - HTTP Request: No. 61 | GET / HTTP/1.1 | User-Agent: curl/8.18.0
  - HTTP Response: No. 65 | Code 200 OK | Server: `Apache/2.4.66 (Ubuntu)`
  - Paquetes DNS (0)
#### Filtros usados
```bash
tcp.flags.syn
tcp.stream eq 2 # (Follow TCP Stream)
ftp.request.command == USER
ftp.request.command == PASS
ftp.response.code == 230
http.request.method == GET
http.response.code == 200
dns
```
#### Comparación de los dos servidores HTTP (Python y Apache)
- `vie-repaso-ubuntu-pcapng` y `mie-http-8080` (semana 2) | Diferencias en `response`
- Python:
  - HTTP/1.0 
  - Server `SimpleHTTP/0.6 Python/3.13.11`
  - Cuando no existe (404) noexiste.html | "File not found" | Connection: close  
- Apache:
  - HTTP/1.1 
  - Server `Apache/2.4.66 (Ubuntu)`
  - ETag: "29b0-66374e62d8175"
  - Accept-Ranges: bytes
  - Vary: Accept-Encoding
  - Cuando no existe (404) noexiste.html | "Not Found" 

### Tarde (Python: Integrador condicionales y funciones)
- `vie_01_clasificador_py`: Salidas
  - [21, 22, 80, 443, 3306, 8080] | 21: FTP (texto plano) | 22: SSH (cifrado) | 80: HTTP (texto plano) | 443: HTTPS (cifrado) | 3306: desconocido | 8080: HTTP alternativo (texto plano)
  - Nmap lunes [21, 22, 8080] | 21: FTP (texto plano) | 22: SSH (cifrado) | 8080: HTTP alternativo (texto plano)
## Sábado
### Noche (Informe)
- Captura: `2015-01-09-traffic-analysis-exercise.pcap` | Packets 503 | Length 450151 bytes | Elapsed 00:01:40
- Víctima: 192.168.204.137 
- Informe completado: [informe-sabado.md](informe-sabado.md)


