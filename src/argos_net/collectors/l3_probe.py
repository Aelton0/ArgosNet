# Coleta Camada 3/4 (Reverse DNS + TCP
from concurrent.futures import ThreadPoolExecutor
from argos_net.models import Device
import socket


def resolve_hostname(ip: str) -> str | None:
    """
    Resolve o hostname de um endereço IP usando reverse DNS.

    Args:
        ip (str): Endereço IP a ser resolvido.

    Returns:
        str: Hostname correspondente ao endereço IP, ou None se não puder ser resolvido.
    """
    try:
        hostname, _, _ = socket.gethostbyaddr(ip)
        return hostname
    except (socket.herror, socket.gaierror, OSError):
        return None

def is_port_open(ip_str: str, port: int, timeout: float = 0.5) -> bool:
    """
    Verifica se uma porta TCP está aberta em um endereço IP.

    Args:
        ip_str  (str): Endereço IP a ser verificado.
        port (int): Porta TCP a ser verificada.
        timeout (float): Tempo limite para a tentativa de conexão.

    Returns:
        bool: True se a porta estiver aberta, False caso contrário.
    """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        try:
            result = sock.connect_ex((ip_str, port))
            return result == 0
        except OSError:
            return False

def probe_device(device: Device, ports: list[int], timeout: float = 0.5) -> Device:
    """
    Realiza sondagem em um dispositivo para obter informações adicionais.

    Args:
        device (Device): Dispositivo a ser sondado.
        ports (list[int]): Lista de portas TCP a serem verificadas.
        timeout (float): Tempo limite para cada tentativa de conexão.

    Returns:
        Device: Dispositivo atualizado com hostname e portas abertas.
    """
    # Resolve o hostname do dispositivo
    ip_str = str(device.ip)  # Converte o IP para string antes de passar para resolve_hostname
    device.hostname = resolve_hostname(ip_str)

    # Verifica quais portas estão abertas
    open_ports = []
    with ThreadPoolExecutor() as executor:
        futures = {executor.submit(is_port_open, ip_str, port, timeout): port for port in ports}
        for future in futures:
            port = futures[future]
            if future.result():
                open_ports.append(port)

    device.open_ports = open_ports
    return device

def probe_devices(devices: list[Device], safe_ports: list[int],
                   timeout: float = 0.5, max_workers: int = 20) -> list[Device]:
    """
    Realiza sondagem em uma lista de dispositivos para obter informações adicionais.

    Args:
        devices (list[Device]): Lista de dispositivos a serem sondados.
        safe_ports (list[int]): Lista de portas TCP a serem verificadas.
        timeout (float): Tempo limite para cada tentativa de conexão.
        max_workers (int): Número máximo de threads para sondagem paralela.

    Returns:
        list[Device]: Lista de dispositivos atualizados com hostname e portas abertas.
    """
    probed_devices = []
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {executor.submit(probe_device, device,
                                    safe_ports, timeout): device for device in devices}
        for future in futures:
            probed_devices.append(future.result())
    return probed_devices