# MQTT Broker Finder
# Author: DeZer0 Tech Team
# Version: v1.0

import usocket
import ujson

print("--- MQTT Broker Finder ---")

def find_mqtt_brokers(subnet):
    """
    Scans a subnet for open MQTT brokers.
    """
    found_brokers = []
    for i in range(1, 255):
        ip = f"{subnet}.{i}"
        addr = usocket.getaddrinfo(ip, 1883)[0][-1]
        s = usocket.socket()
        try:
            s.connect(addr)
            print(f"Found MQTT broker at: {ip}")
            found_brokers.append(ip)
        except OSError:
            pass
        finally:
            s.close()

    results_payload = {
        "type": "mqtt_broker_finder_results",
        "subnet": subnet,
        "brokers": found_brokers
    }

    print("--- Scan Complete ---")
    print("RESULT:" + ujson.dumps(results_payload))

# --- Main execution of this script ---
try:
    with open('config.json', 'r') as f:
        config = ujson.load(f)

    subnet = config.get("subnet", "192.168.1")
    find_mqtt_brokers(subnet)

except OSError:
    print("No config.json file found, using default values.")
    find_mqtt_brokers("192.168.1")

except Exception as e:
    print(f"Script Error: {e}")
