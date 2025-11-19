# Port Scanner
# Author: DeZer0 Tech Team
# Version: v1.0

import usocket
import ujson

print("--- Port Scanner ---")

def scan_ports(target_ip, ports_str):
    """
    Scans a range of ports on a target IP address.
    """
    open_ports = []

    # Parse the ports string
    ports = []
    for part in ports_str.split(','):
        if '-' in part:
            start, end = map(int, part.split('-'))
            ports.extend(range(start, end + 1))
        else:
            ports.append(int(part))

    for port in ports:
        addr = usocket.getaddrinfo(target_ip, port)[0][-1]
        s = usocket.socket()
        try:
            s.connect(addr)
            print(f"Port {port} is open")
            open_ports.append(port)
        except OSError:
            pass
        finally:
            s.close()

    results_payload = {
        "type": "port_scanner_results",
        "target_ip": target_ip,
        "open_ports": open_ports
    }

    print("--- Scan Complete ---")
    print("RESULT:" + ujson.dumps(results_payload))

# --- Main execution of this script ---
try:
    with open('config.json', 'r') as f:
        config = ujson.load(f)

    target_ip = config.get("target_ip")
    ports_str = config.get("ports", "1-1024")

    if target_ip:
        scan_ports(target_ip, ports_str)
    else:
        print("Error: Target IP not provided in config.json")

except OSError:
    print("No config.json file found.")

except Exception as e:
    print(f"Script Error: {e}")
