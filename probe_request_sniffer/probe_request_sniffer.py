# Probe Request Sniffer
# Author: DeZer0 Tech Team
# Version: v1.0

# This tool is a placeholder.
# While raw probe request sniffing is not possible, this script demonstrates
# a similar concept by scanning for nearby Wi-Fi networks.

import network
import ujson
import time

print("--- Probe Request Sniffer ---")

def sniff_probe_requests():
    """
    Scans for nearby Wi-Fi networks and displays their SSIDs.
    """
    sta_if = network.WLAN(network.STA_IF)

    if not sta_if.active():
        sta_if.active(True)

    print("Scanning for Wi-Fi networks...")
    networks_found = sta_if.scan()
    print(f"Found {len(networks_found)} networks.")

    results_payload = {
        "type": "probe_request_sniffer_results",
        "ssids": []
    }

    for ssid, bssid, channel, rssi, authmode, hidden in networks_found:
        results_payload["ssids"].append(ssid.decode('utf-8', 'ignore'))

    print("--- Scan Complete ---")
    print("RESULT:" + ujson.dumps(results_payload))

# --- Main execution of this script ---
try:
    sniff_probe_requests()
except Exception as e:
    print(f"Script Error: {e}")
