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
  - 10.0.2.15 <> 23.192.130.120 (27 MB)
  - 10.0.2.15 <> 104.18.4.159 (4 MB)
  - 10.0.2.15 <> 195.200.68.224 (3 MB)

Aparecen 95 paquetes de inicio de handshake TLS (Client Hello). De los cuales, los nombres más recurrentes fueron: `services.addons.mozilla.org, oldbrightyoungstars.neverssl.com, en.wikipedia.org, upload.wikimedia.org, cdnjs.cloudflare.com, ichef.bbci.co.uk, static.files.bbci.co.uk, cdn.api.bbci.co.uk, cdn.privacy-mgmt, thumb.wikimedia.org`.

### DNS consultados
- Se registraron 546 consultas DNS al servidor 1.1.1.1. 
- Los nombres consultados incluyen: `haveibeenpwned.com, services.addons.mozilla.org, neverssl.com, en.wikipedia.org, example.org, ipv4only.arpa, www.kali.org` y `www.bbc.co.uk`. 
- Respuestas con error: 0

### Protocolos
- Los protocolos con más paquetes fueron los siguientes: 
  - Frame, 100% (37777 paquetes)
  - Ethernet, 100% (37777 paquetes)
  - Internet Protocol Version 4, 98.3% (37142 paquetes)
  - Transmission Control Protocol, 91% (34393 paquetes)
  - Transport Layer Security, 32.7% (12341 paquetes)
  - User Datagram Protocol, 7.2% (2735 paquetes)
  - Internet Protocol Version 6, 1.7% (631 paquetes)
- Paquetes HTTP: 52
- Paquetes TCP: 34980
- Paquetes TLS: 12385
- Paquetes UDP: 2749
- Paquetes QUIC: 1655

### Algo raro
- Anomalías TCP `tcp.analysis.flags`: 1591 paquetes
- Paquetes RST: 196 
  - IPv4: enviados por 10.0.2.15: 84 | recibidos por 10.0.2.15: 29
  - IPv6: enviados por la VM: 0 | recibidos por la VM: 83
  - Dato a destacar: 26 RST entre 10.0.2.15 y 23.192.130.120 (enviados por 10.0.2.15) en 1 segundo, entre t=792.165595716s y t=792.413435614s. Es el mismo host con más tráfico (27 MB).
  - 
- Paquetes http.request (contenido sin cifrar): 26 | Esperado, ya que visité varias páginas en el puerto 80 (neverssl, httpforever)
- Paquetes ICMP: 14
  - Los 14 paquetes registrados como cloudflare (según whois)
  - Enviados por 10.0.2.15 hacia 104.16.143.111 (bloque IPv4 exterior)
  - Type: Destination unreachable (3)
  - Code: 3 (Port unreachable)
  - Paquete original citado: UDP | origen 104.16.143.111:443 | destino 10.0.2.15:48696
- Paquetes ARP: 4 | Transacciones normales, nada anómalo.
  - No. 5117 | `Who has 10.0.2.2?` -> No. 5118 | `10.0.2.2 is at 52:55:0a:00:02:02`

## Conclusión
En 15 minutos y 7 segundos se capturaron 37777 paquetes con 39 hosts IPv4, 10 hosts IPv6, un total de consultas DNS 1092; 546 consultas, 546 respuestas. Además 235 fueron tipo A, 199 fueron tipo AAAA, 112 fueron tipo HTTPS y no se mostraron errores (0).

Hallazgos llamativos: 
  - 24 paquetes con el filtro `dns.qry.name` y el nombre "haveibeenpwned". Es llamativo porque nunca visité ese sitio de forma deliberada.
    - Consultas DNS 12 | Respuestas DNS 12
  - Ejemplos como el anterior hay varios, sin embargo, contienen `cdn` en el nombre: `cdn.privacy-mgmt.com, web-cdn.api.bbci.co.uk, cdn.adsafeprotected.com` y 53 dominios más. Queda pendiente verificar quiénes son, en especial `cdn.adsafeprotected.com`.
