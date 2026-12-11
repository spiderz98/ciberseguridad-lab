# Capas TCP/IP: campos por capa (semana 01)

## Paquete A: HTTP request (captura mie-handshake-dns.pcapng | No. 9 )
| Capa | Línea en Packet Details | Campo | Valor |
|---|---|---|---|
| Física | Frame | Frame Number | 9 |
| Física | Frame | Frame Length | 129 bytes |
| Enlace | Ethernet II | Destination | 52:55:0a:00:02:02 |
| Enlace | Ethernet II | Source | 08:00:27:63:b0:05 |
| Enlace | Ethernet II | Type | IPv4 (0x0800) |
| Red | Internet Protocol Version 4 | Version | 4 |
| Red | Internet Protocol Version 4 | Header Length | 20 bytes |
| Red | Internet Protocol Version 4 | Time to Live | 64 |
| Red | Internet Protocol Version 4 | Protocol | TCP (6) |
| Red | Internet Protocol Version 4 | Source Address | 10.0.2.15 |
| Red | Internet Protocol Version 4 | Destination Address | 104.20.23.154 |
| Transporte | Transmission Control Protocol | Source Port | 42698 |
| Transporte | Transmission Control Protocol | Destination Port | 80 |
| Transporte | Transmission Control Protocol | Sequence Number | 1 |
| Transporte | Transmission Control Protocol | Flags | 0x018 (PSH, ACK) |
| Transporte | Transmission Control Protocol | Window | 64240 |
| Aplicación | Hypertext Transfer Protocol | Request Method | GET |
| Aplicación | Hypertext Transfer Protocol | Request URI | / |
| Aplicación | Hypertext Transfer Protocol | Host | example.com |

## Paquete B: DNS query (captura mie-handshake-dns.pcapng | No. 1 )
| Capa | Línea en Packet Details | Campo | Valor |
|---|---|---|---|
| Física | Frame | Frame Number | 1 |
| Física | Frame | Frame Length | 71 bytes |
| Enlace | Ethernet II | Destination | 52:55:0a:00:02:02 |
| Enlace | Ethernet II | Source | 08:00:27:63:b0:05 |
| Enlace | Ethernet II | Type | IPv4 (0x0800) |
| Red | Internet Protocol Version 4 | Version | 4 |
| Red | Internet Protocol Version 4 | Header Length | 20 bytes |
| Red | Internet Protocol Version 4 | Time to Live | 64 |
| Red | Internet Protocol Version 4 | Protocol | UDP (17) |
| Red | Internet Protocol Version 4 | Source Address | 10.0.2.15 |
| Red | Internet Protocol Version 4 | Destination Address | 1.1.1.1 |
| Transporte | User Datagram Protocol | Source Port | 42395 |
| Transporte | User Datagram Protocol | Destination Port | 53 |
| Transporte | User Datagram Protocol | Length | 37 |
| Aplicación | Domain Name System | Transaction ID | 0x8791 |
| Aplicación | Domain Name System | Flags | 0x0100 Standard query |
| Aplicación | Domain Name System | Queries (nombre) | example.com |
