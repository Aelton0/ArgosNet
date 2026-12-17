# Coleta Camada 2 (ARP broadcast -> IP + MAC)
from scapy.all import ARP, Ether, srp

from argos_net.models import Device


def discover_arp(target_cidr: str, timeout: float = 2.0) -> list[Device]:
    """
    Descobre dispositivos na rede usando ARP broadcast.

    Args:
        target_cidr (str): CIDR alvo da rede.
        timeout (float): Tempo limite para aguardar respostas ARP.

    Returns:
        list[Device]: Lista de dispositivos descobertos na rede.
    """
    # Cria um pacote ARP para o endereço de broadcast
    arp_request = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=target_cidr)
    
    # Envia o pacote e aguarda respostas
    answered, _ = srp(arp_request, timeout=timeout, verbose=False)

    devices = []
    for _, response in answered:
        device = Device(
            ip=response.psrc,
            mac=response.hwsrc,
            hostname=None,  # Hostname não é obtido via ARP
            vendor=None,    # Vendor não é obtido via ARP
            open_ports=[]   # Portas abertas não são obtidas via ARP
        )
        devices.append(device)

    return devices