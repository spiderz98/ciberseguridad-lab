## Lunes
### Mañana (FTP)
- Versión vsftpd: 3.0.5-1
- Cliente FTP instalado (usr/bin/ftp)
- Estado del servicio: active | ss -tlnp `LISTEN *:21`
- Usuario de prueba: `ftptest` | uid 1001 | gid 1001
- FTP login: 230 Login successful | salida pwd `/home/ftptest` | salidas ls 0 | Salida contraseña incorrecta: 530 Login failed
- Nota: 
  - Próxima sesión (16:00), primer paso: `cd cibersegurdad-lab && git pull & mkdir -p semana-02/python`

### Tarde (Python: listas)
- `lun_01_listas.py`: Salidas
  - [0] 21 | [-1] 443 | [1:3] [22, 80] | [:2] [21, 22] | [::-1] [443, 80, 22, 21] | len 4
  - .append(8080) [21, 22, 80, 443, 8080] | .remove(22) [21, 80, 443, 8080] | len 4
- `lun_02_puertos.py`: Salidas
  - Después de append [21, 22, 80, 443, 25, 53] | Después de remove [21, 22, 443, 25, 53] 
  - Cantidad final 5
  - .remove(9999), error: `ValueError: list.remove(x): x not in list`
- Nota:
  - Dejo de escribir las líneas de salida (`wc -l`), ya que no me aporta nada didáctico.
  - Mañana 10:00, primer paso `systemctl status vsftpd --no-pager | head -5`, si no está `active`, `systemctl start vsftpd && wireshark &`
## Martes
### Mañana (Captura del login FTP)
- `mar-ftp-login.pcapng`: 
  - Interfaz `lo` | Packets 68 | Length 8,910 bytes | Elapsed 00:00:39
  - Displayed: ftp (33) | "USER" (2) / No. 6 ::1:38608 -> ::1:21 `Request arg: ftptest` / No. 26 ::1:46682 -> ::1:21 `Request arg: ftptest` | "PASS" (2) / No. 10 ::1:38608 -> ::1:21 `Request arg: ****` / No. 30 ::1:46682 -> ::1:21 `Request arg: ****` | Code 220 (2) `(vsFTPD 3.0.5)` | Code 230 (1) `Login successful`| Code 530 (1) `Login incorrect` (::1:38608)
  - Follow TCP Stream "PASS": stream index(SI) 0 / 1 | `SI_0` 120 bytes / líneas usuario-contraseña (2) / PASS `****` - 530 Login incorrect - QUIT | `SI_1` 412 bytes / líneas usuario-contraseña (2) / 230 Login successful. - SYST - 215 UNIX Type: L8  

### Tarde (Python: listas II)
- `mar_01_listas2.py`: Salidas
  - .count(80) (2) | 21 in `True` | 8080 in `False`
  - .sort() [21, 22, 25, 80, 443] | .sort(reverse=True) [443, 80, 80, 25, 22, 21]
  - for p (443 80 80 25 22 21)
- `mar_02_mensajes.py`: Salidas
  - for p in puertos(1) `Revisando el puerto 21, 22, 80, 443` | for p in puertos(2) `Puerto 21, 22, 25, 80, 443 | está en la lista: True` | for p in puertos(3) `Puerto 21, 22, 25, 80, 443 aparece 1 una vez`
  - .(sort) [21, 22, 25, 80, 443]
  - .append(80) - for p in puertos(3) `Puerto 21, 22, 443 aprece 1 vez` / `Puerto 80 aparece 2 vez`
## Miércoles
### Mañana (Servidor HTTP en Python y captura)
- `http-lab/index.html` | 25 bytes
  - Arranque `Serving HTTP on 0.0.0.0 port 8080 (http://0.0.0.0:8080/) ...` | ss `LISTEN 0.0.0.0:8080 0.0.0.0:* users:(("python3",pid=6931,fd=3))`
- `mie-http-8080.pcapng`:
  - Packets 86 | Length 14 kB | Elapsed 00:01:11
  - headers > GET / HTTP 1.1 - < HTTP/1.0 200 OK
  - tcp.port 8080 (86) | http (14) | request (7) | response (7) | method GET (7) | response 200 (3) | response 404 (4) | `user_agent` "curl" (2)
  - Primer GET: No. 4 | 127.0.0.1:49064 -> 127.0.0.1:8080 | Request URI / | Host localhost:8080 | User-Agent Mozilla/5.0 (X11; Linux x86_64; rv:140.0) Gecko/20100101 Firefox/140.0
  - Primer response: No. 8 | 200 OK | Server SimpleHTTP/0.6 Python/3.13.11 | Content-type text/html | Content-Length 25 | Last-Modified Wed, 16 Dec 2026 10:02:07
  - Petición fuera de /: `noexiste.html` | 404 File not found 
  - Stream Index 0 (primer GET) 649 bytes
- Log del servidor: 11 líneas | IP cliente 127.0.0.1 | GET (/) HTTP/1.1 200 - | GET (/noexiste.html, favicon.ico) HTTP/1.1 404 - `code 404, message File not Found` | Mensaje al apagar `Keyboard interrupt received, exiting`

### Tarde (Python: diccionarios)
- `mie_01_diccionarios.py`: Salidas
  - [21] FTP | .get(80) HTTP | get(8080) None | 8080, `desconocido` 
  - .keys() `dict_keys([21, 22, 80, 443])` | .values() `dict_values(['FTP', 'SSH', 'HTTP', 'HTTPS'])`
  - len (4) | list(.keys) `[21, 22, 80, 443]`
  - cambio (22, 8080) `{21: 'FTP', 22: 'SSH (cifrado)', 80: 'HTTP', 443: 'HTTPS', 8080: 'HTTP alternativo'}`
  - servicios[25], error: `KeyError: 25`
- `mie_02_servicios.py`: Salidas
  - (80) HTTP, True | (53) DNS, True | (9999) no está en el diccionario, False 
  - (HTTP[Texto]) error: `ValueError: invalid literal for int() with base 10: 'HTTP'`
## Jueves
### Mañana (HTTPS, Client Hello y Server Hello)
- `jue-https.pcapng`:
  - Interfaz eth0 | 10.0.2.15 | Length 2,555 kB | Elapsed 00:00:51 | Packets 2471 
  - tls (17) | Client Hello (8) | Server Hello (8) | Certificate (0) | server.name "kali.org" (0)
  - Client Hello 1: No. 27 | TLS 1.2 | Cipher Suites (17) | server_name `cloudflare-ech.com` | supported_versions TLS 1.3, TLS 1.2 
  - Server Hello 1: No. 30 | TLS 1.2 | Cipher Suite `TLS_AES_128_GCM_SHA256` | supported_versions TLS 1.3
  - content_type 23 (2) | No. 2340 | Length (82) bytes | Info: `Application Data` | stream-index 15 | 52 bytes | Texto ilegible
- `mie-http-8080.pcapng`: primer paquete http.request
  - stream-index 0 | 649 bytes | Texto legible [Cliente: Método, Host, User-Agent], [Servidor: Código de respuesta, Server, Content-type, Content-Length]
### Tarde (Python: bucles con diccionarios y range())
- `jue_01_bucles.py`: Salidas
  - puerto, nombre 21 FTP / 22 SSH / 80 HTTP / 443 HTTPS | puerto in servicios 21 / 22 / 80 / 443 | puerto in servicios.values FTP / SSH / HTTP / HTTPS 
  - range(5) 0-1-2-3-4 | range(2, 6) 2-3-4-5 | range(0, 10, 3) 0-3-6-9 | range(len(servicios)) 0-1-2-3
- `jue_02_fstrings.py`: Salidas
  - primer bucle: El puerto 21 corresponde a FTP, 80 a HTTP, 443 a HTTPs, 8080 a HTTP alternativo 
  - valor `contador` (5) | range(3) puerto 21, 80, 443
  - puertos[25] = "SMTP" | + El puerto 53 corresponde a DNS | + valor `contador` (6)
## Viernes 
### Mañana (Repaso)
- `vie_repaso.pcapng`:
  - Interfaz eth0 | Length 105 kB | Elapsed 00:00:42 | Packets 335
  - Handshake example.com | [SYN] No. 174 Time 28.449329892 | [SYN, ACK] No. 175 Time 28.460206229 | [ACK] No. 177 Time 28.460434660 
  - Consulta DNS No. 128 / Transaction ID: 0x63d4 | Respuesta DNS No. 129 / Transaction ID: 0x63d4 | Direcciones `example.com: type A, class IN, addr 104.20.23.154`, `example.com: type A, class IN, addr 172.66.147.243`
  - HTTP `example.com` | Request GET No. 177 | Response HTTP/1.1 200 OK No. 179 [Request URI: /] 
#### Filtros usados
```bash 
# Handshake TCP
tcp.port == 80
http
http.host == "example.com"
tcp.flags.syn 
tcp stream eq 9/4
# Consulta DNS
dns.qry.name == "example.com"
# HTTP Request/Response
http.request.method == "GET"
http.response.code == 200
```
- Plantilla creada: semana-02/informe-sabado.md

### Tarde (Python: Integrador (diccionarios, listas y for))
- `vie_01_resumen_puertos.py`: Salidas
  - conteo.get(p, 0) + 1 {443: 3, 80: 2, 53: 1, 21: 1, 9999: 1, 8080: 1} 
  - 443 3 veces, cifrado True | 80 2 veces, cifrado False | 53, 21, 53, 9999 1 vez, cifrado False
  - claves.sort [21, 53, 80, 443, 8080, 9999]
  - len(claves) 6 | len(observados) 9
- `vie_01_resumen_puertos.py`: observados + [22, 22, 25]
  - conteo.get(p, 0) + 1 {443: 3, 80: 2, 53: 1, 22: 2, 21: 1, 9999: 1, 25: 1, 8080, 1}
  - claves.sort [21, 22, 25, 53, 80, 443, 8080, 9999]
  - len(claves) 8 | len(observados) 12
## Sábado
### Mañana (Informe)
- Captura: `sab-ftp.pcapng` | Packets 77 | Length 10392 bytes | Elapsed 00:00:58
- Captura: `sab-http-https` | Packets 40215 | Length 42468580 bytes | Elapsed 00:14:08
- Informe completado: [informe-sabado.md](informe-sabado.md)



