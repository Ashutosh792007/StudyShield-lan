"""StudyShield (Wi-Fi device blocker)
  sudo python3 main.py scan                    # list devices and their IPs
  sudo python3 main.py start IP1,IP2 MINUTES    # block those devices
  sudo python3 main.py start all MINUTES        # block every other device found
  sudo python3 main.py stop                     # Ctrl+C also works
"""
import os
import sys

import countdown
import scan
from spoof import Jammer


def main():
    if os.geteuid() != 0:
        sys.exit("Run with sudo, it needs raw network access.")
    args = sys.argv[1:]
    cmd = args[0] if args else ""
    if cmd == "scan":
        gw, found = scan.devices()
        print(f"Router (do not target this): {gw}")
        for ip, mac in found:
            if ip != gw:
                print(f"  {ip}   {mac}")
    elif cmd == "start" and len(args) == 3 and args[2].isdigit() and 0 < int(args[2]) <= 480:
        if args[1] == "all":
            gw, found = scan.devices()
            targets = [ip for ip, _ in found if ip != gw]
            if not targets:
                sys.exit("No other devices found on the Wi-Fi right now.")
            print("Blocking:", ", ".join(targets))
        else:
            targets = [ip.strip() for ip in args[1].split(",")]
        countdown.run(Jammer(targets), int(args[2]) * 60)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
