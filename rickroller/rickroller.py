# Rickroller
# Author: DeZer0 Tech Team
# Version: v1.0

import ubluetooth
import ujson
import time

print("--- Rickroller ---")

def rickroll():
    """
    Broadcasts a BLE advertisement for a Rick Astley video.
    """
    ble = ubluetooth.BLE()
    ble.active(True)

    # Construct the advertisement payload
    # This is a URI advertisement for the classic Rick Astley video
    payload = bytearray()
    payload.append(len("https://youtu.be/dQw4w9WgXcQ") + 1)
    payload.append(0x16)  # Service Data - 16-bit UUID
    payload.append(0xFE)  # Eddystone UUID
    payload.append(0xAA)
    payload.append(0x10)  # Eddystone-URL
    payload.append(0x00)  # TX Power
    payload.append(0x03)  # https://
    payload.extend("youtu.be/dQw4w9WgXcQ".encode())


    print("Broadcasting Rickroll advertisement...")

    ble.gap_advertise(100000, adv_data=payload)

    # Keep the advertisement up for 60 seconds
    time.sleep(60)

    ble.gap_advertise(None)
    ble.active(False)

    print("--- Rickroll Complete ---")

    results_payload = {
        "type": "rickroller_results",
        "status": "complete"
    }

    print("RESULT:" + ujson.dumps(results_payload))

# --- Main execution of this script ---
try:
    rickroll()
except Exception as e:
    print(f"Script Error: {e}")
