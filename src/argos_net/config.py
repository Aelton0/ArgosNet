import ipaddress

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

RFC1918_PRIVATE_NETWORKS = [
    ipaddress.ip_network("10.0.0.0/8"),
    ipaddress.ip_network("172.16.0.0/12"),
    ipaddress.ip_network("192.168.0.0/16"),
]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    target_cidr: str = Field(
        default="10.89.1.0/24",
        description="Sub-rede alvo no formato CIDR (apenas IP's privados)"
    )
    safe_ports: list[int] = Field(
        default=[22,53,80,443,3389,5432,8080,9100],
        description="Allowlist estrita de portas TCP para sondagem leve.",
    )
    socket_timeout: float = Field(default=0.5, gt=0.05, le=5.0)
    max_workers: int = Field(default=20, ge=1, le=50)

    @field_validator("target_cidr")
    @classmethod
    def enforce_private_rfc1918(cls, value: str) -> str:
        try:
            network = ipaddress.ip_network(value, strict=False)
            
        except ValueError as err:
            raise ValueError("CIDR inválido") from err

        if network.version != 4:
            raise ValueError("CIDR não é IPv4")
            
        if not any(network.subnet_of(faixa) for faixa in RFC1918_PRIVATE_NETWORKS):
            raise ValueError("CIDR não é uma rede privada RFC1918")


        return network.with_prefixlen

settings = Settings()