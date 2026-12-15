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
