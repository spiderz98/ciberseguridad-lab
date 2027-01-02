## Lunes
### Mañana (Instalar OPNsense con WAN y LAN)
- Versión OPNsense 26.7
- Red interna `lanfw`
- LAN `em1 192.168.50.1/24`
- Roles de las VM:
  - Kali: cliente web | `eth2 192.168.50.11/24`
  - Ubuntu Server: cliente de pruebas de red | `enp0s9 192.168.50.10/24`
- Ping desde Kali -> 192.168.50.1: 4 respuestas | `64 bytes from 192.168.168.50.1: icmp_seq=1/2/3/4 ttl=64 time=2.09/0.847/0.811/0.756 ms`

### Tarde (Python: archivos)
- `lun_01_archivos.py`: Salidas
  - read()-1: Primera linea Segunda linea 
  - read()-2: Se sobrescribio todo
  - Las dos primeras lineas desaparecieron; se perdieron por completo. El archivo quedó únicamente con `Se sobrescribio todo\n`
- `lun_02_puertos_archivo.py`: Salidas
  - (contenido) {21:FTP, 22:SSH, 25:SMTP, 53:DNS, 80:HTTP, 443:HTTPS, 8080:HTTP alternativo}
  - (lineas) ['21:FTP', '22:SSH', '25:SMTP', '53:DNS', '80:HTTP', '443:HTTPS', '8080:HTTP alternativo', '']
  - len(lineas) 8 | Hay 8 líneas a pesar de que hay 7 servicios debido al salto de linea en `lineas = f.read().split("`**\n**`")`
## Martes
### Mañana (DHCP y NAT)
- `http://192.168.50.1` certificado no confiable (autofirmado) 
- WAN `em0 dhcp 10.0.2.15/24 up`
- Kea DHCPv4 | Rango configurado `192.168.50.100 - 192.168.50.200`
  - IP Kali `192.168.50.100/24`
  - IP Ubuntu Server `192.168.50.101/24`
  - Gateway 192.168.50.0 | DNS 192.168.50.1
- Firewall Source NAT, reglas generadas automáticamente
  - WAN | IPv4 | Protocol * | Src LAN network, Loopback network | Port * | Dst * | Port 500 | Translate Source IP WAN address | Translate Source Port * | Description Auto created rule for ISAKMP
  - WAN | IPv4 | Protocol * | Src LAN network, Loopback network | Port * | Dst * | Port * | Translate Source IP WAN address | Translate Source Port * | Description Auto created rule
- ping 8.8.8.8 | 4 packets transmitted, 4 received | rtt min/avg/max/mdev = 12.254/12.485/12.881/0.244 ms
- ping google.com (142.251.128.110) | 4 packets transmitted, 4 received | rtt min/avg/max/mdev = 13.196/13.610/13.901/0.268 ms
- curl `"http_code"` https://www.kali.org | 200

### Tarde (Python: archivos II)
- `mar_01_archivos2.py`: Salidas
  - print(lineas) ['Primera nota\n', 'Primer nota\n', 'Segunda nota\n', 'Tercera nota\n']
  - Diferencias entre imprimir con `strip()` y sin: con strip hay una linea de espacio por cada string
  - Lineas primer ejecución (4) | Segunda ejecución (7)
- `mar_02_archivo2.py`
  - Nota 1: opnsense es una plataforma de enrutamiento y firewall
  - Nota 2: opnsense está basado en FreeBSD
  - Nota 3: instalé la versión 26.7
  - En la tercera corrida muestra las 3 notas.
## Miércoles 
### Mañana (Firewall: denegar por defecto)
- Reglas listadas en LAN por defecto:
  - IPv4 | Protocol * | Src Lan network | Port * | Dst * | Port * | Gateway * | Description Default allow LAN to any rule | Action `Pass` 
  - IPv6 | Protocol * | Src Lan network | Port * | Dst * | Port * | Gateway * | Description Default allow LAN IPv6 to any rule | Action `Pass`
- Deshabilitada la regla por defecto de IPv4 LAN, captura `mie-bloqueado.pcapng`:
  - icmp (4) | `[No response seen]`
  - tcp.syn (20) | Sin SYN/ACK, solo `[TCP Retransmission]`
- Creada las reglas para permitir `ICMP, UDP y TCP (53)`
  - icmp 192.168.50.1 Funciona
  - dig @192.168.50.1 kali.org Funciona
  - curl http_code google.com No funciona

### Tarde (Python: try/except)
- `mie_01_excepciones.py`: Salidas
  - Casos en los que se ejecuta else: `puerto = int('443')`
  - Casos en los que **no** se ejecuta else: `contenido = f.read()` | `puerto = int('abc')`
- `mie_02_leer_archivo.py`: Salidas
  - notas.txt | Contenido: Se sobrescribio todo Fin del programa
  - no_existe.txt | No encontré el archivo "no_noexiste.txt" Fin del programa
  - ../README.md | Contenido: (este mismo archivo) Fin del programa
## Jueves 
### Mañana (Reglas por puerto y protocolo)
- ping 192.168.50.1 Funciona
- Regla, TCP Dst Port 80 Allow:
  - curl --interface eth2 `http://neverssl.com` 200
  - curl --interface eth2 `https://www.kali.org` 000
- Regla, TCP Dst Port 443 Allow:
  - curl --interface eth2 `https://www.kali.org` 200
- NAT simple de VirtualBox aísla VMs entre sí, se necesitaría NAT Network o una zona adicional para exponer un servicio propio a través del firewall.

### Tarde (Python: archivos + try/except combinados)
- `jue_01_reglas.py`:
  - Salida en pantalla: Permitidas: - TCP 80, 443, 21, 22, 53 / - UDP 53 / - ICMP * | Bloqueadas: - TCP 23, 3389 | Procesamiento terminado 
  - Salida en resultados.txt: PERMITIDAS TCP 80, 443, 21, 22, UDP 53, ICMP * | BLOQUEADAS TCP 23, 3389
- `jue_02_mis_reglas.py`: Salida en pantalla
  - TCP 80, 443, UDP 53: permitido 
  - TCP 21, 22: bloqueado
## Viernes
### Mañana (Repaso de anomalías + primera prueba con la DMZ)
- Creada DMZ, IP `192.168.60.10` | Ping respondido (desde OPNsense)
- nmap 192.168.60.10 (Scan sigiloso) | Captura [desde `eth2`] `vie-nmap-dmz.pcapng`:
  - open 21/tcp:ftp, 22/tcp:ssh, 80/tcp:http
  - Filtro usado para chequear puertos abiertos `tcp.port == 21/22/80` | Secuencia:
    - kali.local 39924 -> 21 [SYN] | 192.168.60.10 21 -> 39924 [SYN, ACK] | kali.local 39924 -> 21 [RST]
    - kali.local 39924 -> 22 [SYN] | 192.168.60.10 22 -> 39924 [SYN, ACK] | kali.local 39924 -> 22 [RST]
    - kali.local 39924 -> 80 [SYN] | 192.168.60.10 80 -> 39924 [SYN, ACK] | kali.local 39924 -> 80 [RST]
  - Secuencia en puerto cerrado:
    - kali.local 39924 -> 139 [SYN] | 192.168.60.10 139 -> 39924 [RST, ACK] 
- ARP (ip neigh flush all) | `Who has 192.168.50.1? Tell 192.168.50.100` -> `192.168.50.1 is at 08:00:27:6e:27:e3`
  - Filtro `arp` 
  - Diferencia entre una respuesta ARP legítima y una de ARP Spoofing:
    - Los ARP spoofeados no tienen petición previa, solo son respuestas 
    - En el spoof, las respuestas son muchas (15) a comparación del legítimo que es una sola petición y respuesta
- Repaso: `2014-12-15-traffic-analysis-exercise.pcap`, identificar víctima:
  - Filtro `ip.addr == 192.168.204.0/24` (a simple vista hay muchos paquetes apuntando a la subred 192.168.204.0) 
  - Conversations: aparecen 192.168.204.146, 192.168.204.139 y 192.168.204.137 como actores principales
  - En endpoints comparten la misma ubicación y también son los 3 con mayor tráfico (2.496 / 2,297 / 2,262 paquetes para cada uno)
- Creada plantilla del informe del sábado

### Tarde (Python: script integrador)
- `vie_01_verificador.py`: Salidas
  - En pantalla: TCP 80, 443, 21, 22, / UDP 53 / ICMP * [PERMITE] | TCP 23, 3389 [BLOQUEA] | Verificación terminada
  - La salida en `verificados.txt` es lo mismo a la salida en pantalla, sin `Verificación terminada`
  - Al agregar una linea vacía [`TCP`] en `reglas.txt`:
    - `Linea invalida, se omite: TCP`
## Sábado
- Archivo `sab-verificacion-reglas.pcapng`
- Creada las reglas para permitir el análisis:
  - Allow to LAN -> DMZ: FTP 21 | SSH 22 | HTTP 80 | ICMP
  - Block to LAN -> DMZ: * 
- [Informe completado](informe-sabado.md)
