## Lunes
### Mañana (Instalar OPNsense con WAN y LAN)
- Versión OPNsense 26.7
- Red interna `lanfw`
- LAN `em1 192.168.50.1/24`
- WAN `em0 10.0.2.15/24`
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
