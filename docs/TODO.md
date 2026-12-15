
# TODO 1: Converta 'value' usando ipaddress.ip_network(value, strict=False)

    Verifique se 'network.is_private' é True e 'network.is_loopback' é False (opcional). [ ]
    Se não for rede privada, lance ValueError("Bloqueado: apenas redes privadas são permitidas."). [ ] 
    Retorne str(network) normalizado (ex: 192.168.1.15/24 vira 192.168.1.0/24). [ ]
