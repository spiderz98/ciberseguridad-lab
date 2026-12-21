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
