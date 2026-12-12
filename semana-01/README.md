## Lunes
### Mañana (Wireshark)
- Wireshark: 4.6.3 
- Interfaz: eth0 | IP VM: 10.0.2.15 | Gateway: 10.0.2.2 | DNS: 1.1.1.1
- Captura: lun-captura-01.pcapng | Length: 4,491 kB | Elapsed 00:03:07 | Packets: 4911
- Protocol Hierarchy top 5: Frame (100%) / Data (95.4%) / Internet Protocol Version 4 (2.2%) / Ethernet (1.6%) / User Datagram Protocol - Domain Name System (0.3%) 
- Conversations IPv4 top 3: 10.0.2.15 <> 1.1.1.1 : 23 kB | 10.0.2.15 <> 3.163.143.23 : 3 kB | 10.0.2.15 <> 34.49.51.44 : 12 kB
- Paquete 1: No. 1 | Source 10.0.2.15 | Destination: 1.1.1.1 | Protocol: DNS | Length: 75 bytes 
- Líneas de nivel 1 del paquete 1: 5 líneas: Frame, Ethernet II, Internet Protocol Version 4, User Datagrama Protocol, Domain Name System
- Primer TCP: Ninguno
- Primer DNS: No. 1 | 10.0.2.15 -> 1.1.1.1
- IPv4 con Info TCP (6): 3365 paquetes | primer No.: 5
- Nota: 
  - Proxima Sesión (16:00hs), primer paso: cd `/ciberseguridad-lab && git pull && python3 --version`

### Tarde (Python)
- Python: 3.13.11 | Ruta: /usr/bin/python3
- lun_01_print.py: 4 líneas de salida
- lun_02_variables.py: tipos impresos: interfaz, ip_vm, gateway = str / paquetes, duracion_s = int / captura guardada = bool
- Líneas por script: lun_01_print.py: 6 / lun_02_variables.py: 14
- Nota:
  - Mañana 10:00, primer paso: `cd /ciberseguridad-lab && git pull && wireshark &`

## Martes
### Mañana (Wireshark: filtros)
- dig: 9.20.18-1-Debian
- A1 mar-dns-solo.pcapng (capture filter `port 53`): Packets 12 | Elapsed 00:00:28 | Length 1,796 Bytes
- A1 paquete 1: Src 10.0.2.15 | Dst 1.1.1.1 | Src port 46529 | Dst port 53 | Info: Standard query 0x7bd6 A kali.org OPT
- A1 protocolos en la columna Protocol: DNS
- A2 mar-host.pcapng (capture filter `host DNS`): Packets 4 | `!dns` Displayed 0
- B mar-completa.pcapng (sin capture filter): Packets 3686 | Elapsed 00:01:10 | Length 3,130 kB
- B filtros (Displayed): dns 244 | udp.port == 53 244 | ip.addr == 1.1.1.1 244 | ip.addr == 10.0.2.15 3642 | tcp.port == 443 1729 | tcp.port == 80 69 | dns && ip.addr == 1.1.1.1 244
- Nota: 
  - Próxima sesión (16:00), primer paso: `cd /ciberseguridad-lab && git pull && python3 --version`

### Tarde (Python: tipos y conversión)
- Ej 1: <class 'str'> <class 'int'> - 4992 | Ej. 2: puerto 53 - <class 'str'> | Ej. 3: 0.75 <class 'float'> - 0 | Ej. 4: False True False True - 1 0
- Ej. 5, último renglón del error: ValueError: invalid literal for int() with base 10: '12a'
- mar_01_tipos.py: 26 líneas
- Nota:
  - Mañana 10:00, primer paso: `cd /ciberseguridad-lab && git pull && wireshark &`

## Miércoles
### Mañana (Wireshark: handshake TCP y DNS) 
- Captura: mie-handshake-dns.pcapng | Packets 128 | Elapsed 00:00:45 | Length 71 kB
- Displayed: syn==1 6 | syn sin ack 4 | syn con ack 2 | SYN puerto 80 2 | SYN puerto 433 2
- Primer SYN: No. 5 | [fd17:625c:f037:2:d956:d23a:b11c:ccf6]:40616 -> [2606:4700:10::6814:179a]:80  | Info: `40616 -> 80 [SYN] Seq=0 Win=64800 Len=0 MSS=1440 SACK_PERM TSval=3224338709 TSecr=0 WS=256` | Stream Index: 0
- tcp.stream == 0: Displayed 2 
  - fila 1: No. 5 | Time 0.011024498 | [fd17:625c:f037:2:d956:d23a:b11c:ccf6]:40616 -> [2606:4700:10::6814:179a]:80  | Info: `40616 -> 80 [SYN] Seq=0 Win=64800 Len=0 MSS=1440 SACK_PERM TSval=3224338709 TSecr=0 WS=256`
  - fila 2: No. 19 | Time 21.012850885 | [2606:4700:10::6814:179a]:80 -> [fd17:625c:f037:2:d956:d23a:b11c:ccf6]:40615 | Info: `80 -> 40616 [RST, ACK] Seq=1 Ack=1 Win=65535 Len=0` 
- tcp.stream == 1 (con SYN-ACK): Displayed 11
  - fila 1: No. 6 | Time 0.212847886 | 10.0.2.15:42698 -> 104.20.23.154:80 | Info: `42698 -> 80 [SYN] Seq=0 Win=64240 Len=0 MSS=1460 SACK_PERM TSval=3656254757 TSecr=0 WS=256`
  - fila 2: No. 7 | Time 0.225683364 | 104.20.23.154:80 -> 10.0.2.15:42698 | Info: `80 -> 42698 [SYN, ACK] Seq=0 Ack=1 Win=65535 Len=0 MSS=1460`
  - fila 3: No. 8 | Time 0.225711493 | 10.0.2.15:42698 -> 104.20.23.154:80 | Info: `42698 -> 80 [ACK] Seq=1 Ack=1 Win=64240 Len=0`
- DNS example.com: Displayed 6
  - Consulta: No. 1 | Time 0.000000000 | 10.0.2.15 -> 1.1.1.1 | Transaction ID 0x8791 | Info: `Standard query 0x8791 A example.com`
  - Respuesta: No. 3 | Time 0.010493745 | 1.1.1.1 -> 10.0.2.15 | Transaction ID 0x8791 | Info: `Standard query response 0x8791 A example.com A 104.20.23.154 A 172.66.147.243` | Address 104.20.23.154 (TTL 110) - 172.66.147.243 (TTL 110)
- DNS kali.org: Displayed 4
- Nota:
  - Probablemente debería dejar de escribir esto.. a menos que cambie de plan.
  - Próxima sesión (16:00), primer paso: `cd ciberseguridad-lab && git pull & python3 --version`

### Tarde (Python: strings)
- mie_01_strings.py 
  - dominio[4] k | dominio[-3:] org | dominio[::-1] gro.ilak.www | upper() WWW.KALI.ORG
  - len(dominio) 12 | count(".") 2 | find("kali") 4 | replace("www.", "") kali.org
  - partes ['www', 'kali', 'org'] | len(partes) 3
- mie_02_dominio.py
  - Con `www.kali.org`: Subdominio: www | Nombre: kali | TLD: org
  - Con `www.wikipedia.org`: Subdominio: www | Nombre: wikipedia | TLD: org
  - Con `example.com`, error: `IndexError: list index out of range`
- Líneas: mie_01_strings.py 32 | mie_02_dominio.py 12

## Jueves
### Mañana (Wireshark: HTTP y HTTPS)
- Captura: jue-http-https.pcapng | Packets 468 | Elapsed 00:01:11 | Length 146 kB
- Displayed: http 10 | http.request 5 | http.response 5 | http.host contains "neverssl.com" 3
  - Request 1: No. 14 | Método GET | URI / | Versión HTTP/1.1 | Host example.com | User-Agent curl/8.18.0
  - Request 2: No. 51 | Método GET | URI /success.txt?ipv4 | Versión HTTP/1.1 | Host: detectportal | User-Agent Mozilla/5.0 # el ejercicio pedía hacer todo con curl, pero el host "neverssl.com" no respondía con este comando, por lo cual navegué a esa página desde el navegador. Esa es la razón por la cual hay un request del portal de Firefox.
  - Response 1: No. 16 | 172.66.147.243 -> 10.0.2.15 | Código 200 OK | Content-Type text/html | Connection keep-alive
  - Response 2: No. 53 | 151.101.1.91 -> 10.0.2.15 | Código 200 OK | Connection close
- Follow TCP Stream HTTP: stream 2 | Entire conversation 1,011 bytes
  - Primera línea petición: `GET / HTTP/1.1`
  - Primera línea respuesta: `HTTP/1.1 200 OK`
- Displayed HTTPs: tls 111 | Client Hello 7 | server_name kali.org 1 | content_type == 23 4 | http en 443 0 
  - Client Hello: No. 108 | Server Name "www.kali.org"
- Application Data fila 1: No. 59 | 10.0.2.15 -> 34.107.243.93 | Length 86 Bytes | Info `Application Data`
  - Follow TCP Stream HTTPS: Entire conversation 112 bytes

### Tarde (Python: print e input)
- jue_01_input.py con Kali y 443: Kali <class 'str'> / 443 <class 'str'> / 444 <class 'int'>
- jue_01_input.py con puerto abc, error: `ValueError: invalid literal for int() with base 10: 'abc'`
- jue_02_mensaje.py
  - www.kali.org: Caracteres 12 | Partes 3 | Primera www | Última org
  - 10.0.2.15: Caracteres 9 | Partes 4 | Primera 10 | Última 15
  - neverssl.com: Caracteres 12 | Partes 2 | Primera neverssl | Última com
  - (vacío): Caracteres 0 | Partes 1 | Primera - | Última - 
- Líneas: jue_01_input.py 8 | jue_02_mensaje.py 10

## Viernes
### Mañana (Wireshark: capas y cuaderno de comandos)
- Paquete A (HTTP request): captura mie-handshake-dns.pcapng | No. 9  
- Paquete B (DNS query): captura mie-handshake-dns.pcapng | No. 1
- Detalle de campos en [capas-tcpip.md](capas-tcpip.md)
- ping gateway 10.0.2.2: 4 transmitted | 4 received | 0% packet loss | rtt min/avg/max/mdev = 0.281/0.626/1.478/0.494 ms
- ping example.com: 4 transmitted | 4 received | 0% packet loss | rtt min/avg/max/mdev = 13.028/13.151/13.238/0.106 ms
- dig example.com: status NOERROR | ANSWER 2 | Query time 16 msec | SERVER 1.1.1.1#53(1.1.1.1) (UDP) | Direcciones 104.20.23.154 / 172.66.147.243
- ss -tuln: 3 Líneas | Netid y puertos locales: tcp / 0.0.0.0:22
- ss -tn established: 1 línea

### Tarde (Python: integrador, informe y repaso)
- vie_01_resumen.py Líneas: 20
  - Corrida 1 (example.com): paquetes por segundo (pps) 2.84 | tipos int / float / bool
  - Corrida 2 (www.kali.org): pps 6.59 | tipos int / float / bool
  - Corrida 3 (duración 0), error: `ZeroDivisionError: float division by zero`
- Repaso: commits 15 | scripts en semana-01/python 8 | capturas en semana-01/capturas 6 | líneas en comandos.md 84
- Plantilla creada: semana-01/informe-sabado

## Sábado
### Mañana (Wireshark: informe de navegación)
- Captura: sab-navegacion.pcap | Packets 37777 | Elapsed 00:15:07 | Tamaño 38 MB
- Endpoints IPv4: 39 filas | tls Client Hello 95 | consultas DNS 546 | rcode != 0: 0 
- Algo raro (Displayed): tcp.analysis.flags 1591 | reset 196 | http.request 26 | icmp 14 | arp 4
- Informe completado: [informe-sabado.md](informe-sabado.md)
- Nota: 
  - Próxima sesion (lunes), primer paso: `cd ciberseguridad-lab && git pull && mkdir -p semana-02/capturas`

