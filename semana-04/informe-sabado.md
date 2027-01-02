# Informe: verificación de reglas de firewall en OPNsense (semana 04)
## Objetivo 
Probar, una por una, las reglas de firewall configuradas en OPNsense durante la semana (ICMP, DNS, HTTPS, FTP, SSH) contra la DMZ, capturando el tráfico con Wireshark, y documentar para cada regla el resultado esperado frente al resultado realmente observado.

## Captura
- Archivo: `sab-verificacion-reglas.pcapng`
- Packets: 1265
- Elapsed: 00:01:19
- Length 178604 bytes

## Reglas probadas
| Regla | Resultado esperado | Resultado observado | Evidencias (No. de paquetes) | 
|---|---|---|---|
| ICMP | Pass | Pass | 6 |
| DNS | Pass | Pass | 2 |
| HTTP | Pass | Pass | 2 |
| HTTPS | Block | Block | 0 |
| FTP | Pass | Pass | 28 |
| SSH | Pass | Pass | 1157 |
## Análisis
Análisis de cada puerto por filtro y conexión: 
- ICMP: 6 paquetes, 3 requests y 3 replies. Filtro `icmp`
- DNS: 2 paquetes, 1 query y 1 response. Filtro `dns` y `dns.flags.response == 1`. 
- HTTP: 
  - 2 paquetes, 1 HEAD / y 1 200 OK. Filtro `http`
  - 3-way handshake completo, filtro `tcp.port == 80`: [SYN] -> [SYN, ACK] -> [ACK] -> (HEAD / HTTP/1.1) -> [ACK] -> (HTTP/1.1 200 OK) -> [ACK] -> [FIN, ACK] | Displayed (10)
- HTTPS:
  - 0 conexiones abiertas (sin Client Hello), filtro `tls.handshake.type == 1`, (0)
  - Intento de conexión, filtro `tcp.port == 443` (2): [SYN] -> [RST, ACK]  
- FTP: 
  - 9 solicitudes de comando, filtro `ftp.request.command`
  - 12 codigos de respuesta, filtro `ftp.response.code`
  - Los otros 7 paquetes restantes son parte de la respuesta 211-Features: 
  - Handshake completo (47), filtro `tcp.port == 21` 
  - Login completo y texto plano, filtros `ftp.request.command == USER`, `ftp.request.command == PASS`
- SSH:
  - Handshake TCP completo (1188), filtro `tcp.port == 22`
  - 1157 paquetes SSH de los cuales 1152 son **encriptados**
  - Banner SSH en `Follow TCP stream`: 192.168.50.100:`SSH-2.0-OpenSSH_10.2p1 Debian-3` | 192.168.60.10:`SSH-2.0-OpenSSH_10.0p2 Debian-7+deb13u4`
## Conclusión
Las reglas creadas durante la semana funcionaron según lo esperado una vez resuelto el problema de topología: al principio, probar reglas contra servicios en la misma red (LAN <-> LAN) daba resultados engañosos, porque ese tráfico nunca cruza el firewall. Armar una DMZ en una interfaz separada permitió verificar de forma confiable que cada regla de puerto filtra exactamente lo que dice filtrar.\n
Quizás el hallazgo más importante de la semana fue el riesgo de una regla _global_ con protocolo y destino "`*`": al deshabilitarla se bloqueó también ICMP y DNS, que no eran el objetivo de la prueba, lo que muestra la importancia de revisar el alcance exacto de una regla antes de tocarla en producción.\n
Al crear las reglas para lograr la conexión LAN -> DMZ fui capaz de habilitar todos los servicios en la máquina Debian. Los servicios FTP, SSH, HTTP y el protocolo ICMP hacia el destino 192.168.60.10 y el servicio DNS hacia el destino 192.168.60.1.\n
El resultado esperado para HTTPS se da así ya que, por defecto, no hay regla que habilite todas las conexiones entrantes a la DMZ; eso significa que ni siquiera el propio firewall (es decir, la VM Debian) puede realizar consultas DNS y HTTPS. Crear esa regla me permitió _testear_ desde el Debian Server las consultas DNS.

