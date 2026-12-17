from argos_net.collectors.l2_arp import discover_arp


class FakeResponse:
    def __init__(self, psrc = "10.89.1.10", hwsrc = "aa:bb:cc:11:22:33"):
        self.psrc = psrc
        self.hwsrc = hwsrc 

def fake_srp(*args, **kwargs):
    return [(None, FakeResponse())], []

def test_discover_arp(monkeypatch):
    monkeypatch.setattr("argos_net.collectors.l2_arp.srp", fake_srp)
    devices = discover_arp("10.89.1.0/24")
    assert len(devices) == 1
    assert devices[0].mac == "aa:bb:cc:11:22:33"