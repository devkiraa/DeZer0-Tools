# MAC Address Spoofer
# Author: DeZer0 Tech Team
# Version: v1.0

import network
import ujson
import ubinascii
import urandom

print("--- MAC Address Spoofer ---")

def spoof_mac_address():
    """
    Changes the MAC address of the ESP32 to a new, random one.
    """
    sta_if = network.WLAN(network.STA_IF)
    sta_if.active(False)

    original_mac_bytes = sta_if.config('mac')
    original_mac_str = ubinascii.hexlify(original_mac_bytes, ':').decode()

    # Generate a random MAC address
    new_mac_bytes = urandom.randbytes(6)
    new_mac_str = ubinascii.hexlify(new_mac_bytes, ':').decode()

    # The MAC address needs to have a specific bit set to be a locally administered MAC address
    new_mac_list = list(new_mac_bytes)
    new_mac_list[0] = (new_mac_list[0] | 0x02) & 0xfe
    new_mac_bytes = bytes(new_mac_list)
    new_mac_str = ubinascii.hexlify(new_mac_bytes, ':').decode()

    print(f"Original MAC address: {original_mac_str}")
    print(f"Attempting to set new MAC address: {new_mac_str}")

    sta_if.config(mac=new_mac_bytes)
    sta_if.active(True)

    # Verify the change
    current_mac_bytes = sta_if.config('mac')
    current_mac_str = ubinascii.hexlify(current_mac_bytes, ':').decode()

    if current_mac_str == new_mac_str:
        print("--- MAC Address Spoofed Successfully ---")
        status = "complete"
    else:
        print("--- MAC Address Spoofing Failed ---")
        status = "failed"


    results_payload = {
        "type": "mac_address_spoofer_results",
        "original_mac": original_mac_str,
        "new_mac": new_mac_str,
        "current_mac": current_mac_str,
        "status": status
    }

    print("RESULT:" + ujson.dumps(results_payload))

# --- Main execution of this script ---
try:
    spoof_mac_address()
except Exception as e:
    print(f"Script Error: {e}")
