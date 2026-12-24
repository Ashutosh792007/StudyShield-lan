"""List devices on the Wi-Fi so you can pick which ones to block."""
from scapy.all import ARP, Ether, srp

import network


def devices():
    gw, iface = network.gateway_and_iface()
    net = gw.rsplit(".", 1)[0] + ".0/24"
    pkt = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=net)
    answers, _ = srp(pkt, iface=iface, timeout=3, verbose=False)
    return gw, sorted({(r.psrc, r.hwsrc) for _, r in answers})
