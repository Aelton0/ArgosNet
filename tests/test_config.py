# Garante bloqueio de IPs públicos (guardrail)
import pytest
from pydantic import ValidationError

from argos_net.config import Settings


def test_settings():
    settings = Settings()
    assert settings.target_cidr == "10.89.1.0/24"
    assert settings.safe_ports == [22, 53, 80, 443, 3389, 5432, 8080, 9100]
    assert settings.socket_timeout == 0.5
    assert settings.max_workers == 20

def test_target_cidr_validation():
    alvo = Settings(target_cidr="192.168.1.15/24")
    assert alvo.target_cidr == "192.168.1.0/24"

def test_target_cidr_invalid():
    list_of_invalid_cidrs = ["8.8.8.8/32", "127.0.0.1/32", "fd00::/8","rede-invalida"]
    for cidr in list_of_invalid_cidrs:
        with pytest.raises(ValidationError):
            Settings(target_cidr=cidr)