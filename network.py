"""Find this laptop's gateway (router) IP and the Wi-Fi interface name."""
import re
import subprocess


def gateway_and_iface():
    out = subprocess.run(["ip", "route", "show", "default"],
                         capture_output=True, text=True, check=True).stdout
    m = re.search(r"default via (\S+) dev (\S+)", out)
    if not m:
        raise SystemExit("No network connection found.")
    return m.group(1), m.group(2)
