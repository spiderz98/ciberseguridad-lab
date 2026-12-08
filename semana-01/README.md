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


