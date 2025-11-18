# BLE Spoofer
# Author: DeZer0 Tech Team
# Version: v1.0

import ubluetooth
import ujson
import time

print("--- BLE Spoofer ---")

def spoof_advertisement(name):
    """
    Broadcasts a BLE advertisement with a custom name.
    """
    ble = ubluetooth.BLE()
    ble.active(True)

    # Construct the advertisement payload
    payload = bytearray()
    payload.append(len(name) + 1)
    payload.append(0x09)  # Complete local name
    payload.extend(name.encode())

    print(f"Spoofing advertisement with name: {name}")

    ble.gap_advertise(100000, adv_data=payload)

    # Keep the advertisement up for 30 seconds
    time.sleep(30)

    ble.gap_advertise(None)
    ble.active(False)

    print("--- Spoofing Complete ---")

    results_payload = {
        "type": "ble_spoofer_results",
        "name": name,
        "status": "complete"
    }

    print("RESULT:" + ujson.dumps(results_payload))

# --- Main execution of this script ---
try:
    with open('config.json', 'r') as f:
        config = ujson.load(f)

    name = config.get("name", "Free-BLE")
    spoof_advertisement(name)

except OSError:
    print("No config.json file found, using default values.")
    spoof_advertisement("Free-BLE")

except Exception as e:
    print(f"Script Error: {e}")
