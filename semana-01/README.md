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


