# Beacon Frame Spoofer
# Author: DeZer0 Tech Team
# Version: v1.0

import network
import ujson
import time

print("--- Beacon Frame Spoofer ---")

def spoof_beacon_frame(ssid):
    """
    Creates a fake Wi-Fi network with the given SSID.
    """
    ap_if = network.WLAN(network.AP_IF)
    ap_if.active(True)
    ap_if.config(essid=ssid, authmode=network.AUTH_OPEN)

    print(f"Spoofing beacon frame for SSID: {ssid}")

    # Keep the network up for 30 seconds
    time.sleep(30)

    ap_if.active(False)

    print("--- Spoofing Complete ---")

    results_payload = {
        "type": "beacon_frame_spoofer_results",
        "ssid": ssid,
        "status": "complete"
    }

    print("RESULT:" + ujson.dumps(results_payload))

# --- Main execution of this script ---
try:
    with open('config.json', 'r') as f:
        config = ujson.load(f)

    ssid = config.get("ssid", "Free Public Wi-Fi")
    spoof_beacon_frame(ssid)

except OSError:
    print("No config.json file found, using default values.")
    spoof_beacon_frame("Free Public Wi-Fi")

except Exception as e:
    print(f"Script Error: {e}")
