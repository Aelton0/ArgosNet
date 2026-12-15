from datetime import UTC, datetime
from ipaddress import IPv4Address

from pydantic import BaseModel, Field


class Device(BaseModel):
    ip: IPv4Address = Field(..., description="Endereço IPv4 do dispositivo") # Endereço logico
    mac: str | None = Field(default=None, description="Endereço MAC do dispositivo")
    hostname: str | None = Field(default=None, description="Nome do host do dispositivo")
    vendor: str | None = Field(default=None, description="Fabricante do dispositivo")
    open_ports: list[int] = Field(default_factory=list, description="Portas abertas no dispositivo")

class NetworkSnapshot(BaseModel):
    target_cidr: str = Field(..., description="CIDR alvo da rede")
    collected_at: datetime = Field(default_factory=lambda: datetime.now(UTC),
                                    description="Data e hora da coleta do snapshot")
    devices: list[Device] = Field(default_factory=list, description="Lista de dispositivos na rede")