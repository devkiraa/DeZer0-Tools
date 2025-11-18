# Client Analyzer
# Author: DeZer0 Tech Team
# Version: v1.0

import network
import ujson
import time
import ubinascii

print("--- Client Analyzer ---")

def analyze_clients():
    """
    Creates an access point and lists the MAC addresses of any clients that connect to it.
    """
    ap_if = network.WLAN(network.AP_IF)
    ap_if.active(True)
    ap_if.config(essid="DeZer0-Analyzer", authmode=network.AUTH_OPEN)

    print("Access point created. SSID: DeZer0-Analyzer")
    print("Waiting for clients to connect...")

    # Wait for 30 seconds for clients to connect
    time.sleep(30)

    connected_clients = ap_if.status('stations')

    print(f"Found {len(connected_clients)} clients.")

    results_payload = {
        "type": "client_analyzer_results",
        "clients": []
    }

    for client in connected_clients:
        results_payload["clients"].append(ubinascii.hexlify(client[0], ':').decode())

    ap_if.active(False)

    print("--- Analysis Complete ---")
    print("RESULT:" + ujson.dumps(results_payload))

# --- Main execution of this script ---
try:
    analyze_clients()
except Exception as e:
    print(f"Script Error: {e}")
