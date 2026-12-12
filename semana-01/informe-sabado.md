# Informe: sesión de navegación (semana 01)

## Objetivo
Capturar 15 minutos de navegación desde la máquina virtual de Kali y registrar qué hosts, consultas DNS y protocolos aparecen, y si hay algo fuera de lo común.

## Qué capturé
- Archivo: sab-navegacion.pcapng
- Fecha y hora: 2026-12-12 11:04:12
- Duración (Elapsed): 00:15:07
- Packets: 37777
- Tamaño: 38 MB
- Interfaz: eth0 | IP VM: 10.0.2.15

## Hallazgos
### Hosts
Aparecen 39 hosts distintos. 
- Los 3 con más tráfico fueron:
  - 10.0.2.15 -> 23.192.130.120 (27 MB)
  - 10.0.2.15 -> 104.18.4.159 (4 MB)
  - 10.0.2.15 -> 195.200.68.224 (3 MB)

Aparecen 95 paquetes de inicio de handshake TLS (Client Hello). De los cuales, los nombres más recurrentes fueron: `services.addons.mozilla.org, oldbrightyoungstars.never.ssl.com, en.wikipedia.org, upload.wikimedia.org, cdnjs.cloudflare.com, ichef.bbci.co.uk, static.files.bbci.co.uk, cdn.api.bbci.co.uk, upload.wikimedia.org, thumb.wikimedia.org`.

### DNS consultados
- Se registraron 546 consultas DNS al servidor 1.1.1.1. 
- Los nombres consultados incluyen: `haveibeenpwned.com, services.addons.mozilla.org, neverssl.com, en.wikipedia.org, example.org, ipv4only.arpa, www.kali.org` y `www.bbc.co.uk`. 
- Repuestas con error: 0

### Protocolos
- Los protocolos con más paquetes fueron los siguientes: 
  - Frame, 100% (37777 paquetes)
  - Ethernet, 100% (37777 paquetes)
  - Internet Protocol Version 4, 98.3% (37142 paquetes)
  - Transmission Control Protocol, 91% (34393 paquetes)
  - Transport Layer Security, 32.7% (12341 paquetes)
- Paquetes HTTP: 52
- Paquetes TCP: 34980
- Paquetes TLS: 12385
- Paquetes UDP: 2749
- Paquetes QUIC: 1655

### Algo raro
- Anomalías TCP `tcp.analysis.flags`: 1591 paquetes
- Paquetes RST: 196 
  - Dato a destacar: en un plazo de 1 segundo, se enviaron 26 paquetes RST a la dirección `23.192.130.120`.
- Paquetes http.request (contenido sin cifrar): 26 | Esperado, ya que visité varias páginas en el puerto 80 (neverssl, httpforever)
- Paquetes ICMP: 14
  - Los 14 paquetes fueron enviados a la dirección `104.16.143.111`, registrado como cloudflare (según whois)
  - Info. de los 14 paquetes: `Destination unreachable (Port unreachable)`
- Paquetes: 4 | Transacciones normales, nada anómalo.
  - No. 5117 | `Who has 10.0.2.2?` -> No. 5118 | `10.0.2.2 is at 52:55:0a:00:02:02`

## Conclusión
En 15 minutos y 7 segundos se capturaron 37777 paquetes con 39 hosts IPv4, 10 hosts IPv6, un total de consultas DNS 1092; de las cuales 546 fueron respuestas, 235 fueron tipo A, 199 fueron tipo AAAA y no se mostraron errores (0).

Hallazgos llamativos: 
  - 24 paquetes con el filtro `dns.qry.name` y el nombre "haveibeenpwned". Es llamativo porque nunca visité ese sitio a mi voluntad. 
  - Ejemplos como el anterior hay varios, sin embargo, corresponden a CDNs: `cdn.privacy-mgmt.com, web-cdn.api.bbci.co.uk, cdn,adsafeprotected.com`, etc.
