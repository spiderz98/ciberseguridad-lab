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
- Nota
  - Dejo de escribir las líneas de salida (`wc -l`), ya que no me aporta nada didáctico.
  - Mañana 10:00, primer paso `systemctl status vsftpd --no-pager | head -5`, si no está `active`, `systemctl start vsftpd && wireshark &`

