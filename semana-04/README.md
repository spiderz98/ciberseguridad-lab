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
