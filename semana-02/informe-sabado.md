# Informe: HTTP vs HTTPS vs FTP (semana 02)

## Objetivo
Capturar una sesión de cada protocolo (HTTP, HTTPS, FTP) durante 15 minutos, compararlas y definir: qué datos se ven en cada uno, qué riesgos hay y cuál protege mejor. 

## Qué capturé 
### HTTP y HTTPS
- Archivo: `sab-http-https.pcapng`
- Fecha y hora: 2026-12-19 11:25:59
- Duración (Elapsed): 00:14:08
- Packets: 40215
- Tamaño: 42468580 bytes
- Interfaz: eth0
### FTP 
- Archivo: `sab-ftp.pcapng`
- Fecha y hora: 2026-12-19 10:58:59
- Duración (Elapsed): 00:00:58
- Packets: 77
- Tamaño: 10392 bytes
- Interfaz: lo

## Hallazgos
### HTTP
- Displayed: http (53) | request (27) | response (26) | GET (26) | POST (1) | code 200 (24)  
- neverssl GET No. 162 | stream-index (12) | 3,861 bytes
  - URI / | Host: neverssl.com | User-Agent: Mozilla/5.0 | 200 OK | Content-Type: text/html
  - Texto plano: cabeceras (mencionadas arriba) | Cuerpo de la página comprimido en gzip 
### HTTPS
- Displayed: port 443 (30282) | tls (6409) | quic (8062) | Client Hello (86) | Server Hello (83) | Certificate (1) | 
- SNI=cdn.kaspersky.com Client Hello No. 29092 | stream-index (101) | 7,821 bytes | TLS 1.2 | Cipher Suites 17 
  - **CIFRADO**
#### Protocolos 
- Protocolos con más paquetes de la captura `sab-http-https.pcapng`:
  - Internet Protocol Version 4, 98.8% (39731 paquetes)
  - TCP, 76.2% (30663 paquetes)
  - UDP, 22.5% (9068 paquetes)
  - QUIC IETF, 20% (8062 paquetes)
  - TLS, 15.8% (6356 paquetes)
### FTP
- Displayed: ftp (38) | ftp-data (2) | "USER" (1) | "PASS" (1) | "RETR" (1)
- Protocolos con más paquetes: 
  - Frame, Ethernet, 100% (77 paquetes)
  - Internet Protocol Version 6, 100% (77 paquetes)
  - TCP, 100% (77 paquetes)
  - FTP, 49.4% (39 paquetes)
  - FTP Data, 2.6% (2 paquetes)
- "PASS" No. 10 | stream-index (0) | 671 bytes 
  - Texto plano: USER `ftptest` | PASS `****` | RETR `prueba.txt` | QUIT
  - Src Port 53716 | Dst Port 21
- "ftp-data" No. 40 | stream-index (1) | 68 bytes
  - Texto plano: LIST - `-rw-r--r-- 1 1001  1001  31 Dec 19 10:51 prueba.txt`
  - Src Port 53214 | Dst Port 9128
## Riesgos
En los casos tomados de HTTP y FTP, el contenido de las páginas (HTTP) y los comandos (FTP) es texto legible, por lo que no están cifrados.\
En **HTTP** se leyeron el Host y el User-Agent; el cuerpo de las páginas estaba comprimido en `gzip`, y Wireshark los descomprime sin ninguna clave.\
**FTP** sin cifrado sufre de lo mismo: el texto legible muestra el usuario y contraseña que usé para iniciar sesión, además de los comandos para navegar por la sesión, como `pwd`, `ls` y `get`.\
**HTTPS**, en cambio, protege los datos de todas las sesiones que hice: entre los hosts `youtube.com microsoft.com kaspersky.com` se usaron los protocolos TLS (sobre TCP) y QUIC (sobre UDP) como método de protección. Siguen siendo visibles el nombre del host (SNI), las IP, tamaño y el momento de los paquetes.\
De los tres, HTTPS es el que mejor protege el contenido. 
## Conclusión
Aunque en un entorno cerrado, ya que estoy desde mi lab, es visible la falta de seguridad en los protocolos FTP y HTTP. Navegué y utilize formularios (en `httpbin.org`), no hubo investigación a profundidad sobre ese asunto; no se anotaron datos. Queda pendiente en el futuro investigar sobre el método "POST".\
Adicionalmente, olvidé la contraseña del servidor FTP y la recuperé de la captura del martes (`mar-ftp-login.pcapng`) donde estaban legibles. Quién capture tráfico FTP obtiene las credenciales en texto plano.
