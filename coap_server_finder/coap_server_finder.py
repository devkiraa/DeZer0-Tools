# CoAP Server Finder
# Author: DeZer0 Tech Team
# Version: v1.0

import ujson
from microcoapy import coap
from microcoapy import defines
import usocket

print("--- CoAP Server Finder ---")

def find_coap_servers(subnet):
    """
    Scans a subnet for open CoAP servers.
    """
    found_servers = []
    for i in range(1, 255):
        ip = f"{subnet}.{i}"
        try:
            client = coap.Coap()
            client.start()

            # Send a GET request to the .well-known/core resource
            message_id = client.get(ip, 5683, ".well-known/core")

            # Wait for a response
            response = client.poll(1000)

            if response:
                print(f"Found CoAP server at: {ip}")
                found_servers.append(ip)

            client.stop()

        except Exception as e:
            # print(f"Error scanning {ip}: {e}")
            pass

    results_payload = {
        "type": "coap_server_finder_results",
        "subnet": subnet,
        "servers": found_servers
    }

    print("--- Scan Complete ---")
    print("RESULT:" + ujson.dumps(results_payload))

# --- Main execution of this script ---
try:
    with open('config.json', 'r') as f:
        config = ujson.load(f)

    subnet = config.get("subnet", "192.168.1")
    find_coap_servers(subnet)

except OSError:
    print("No config.json file found, using default values.")
    find_coap_servers("192.168.1")

except Exception as e:
    print(f"Script Error: {e}")
