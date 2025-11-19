# Wi-Fi Strength Analyzer
# Author: DeZer0 Tech Team
# Version: v1.0

import network
import ujson
import time

print("--- Wi-Fi Strength Analyzer ---")

def analyze_wifi_strength():
    """
    Scans for nearby Wi-Fi networks and displays their signal strength (RSSI).
    """
    sta_if = network.WLAN(network.STA_IF)

    if not sta_if.active():
        sta_if.active(True)

    print("Scanning for Wi-Fi networks...")
    networks_found = sta_if.scan()
    print(f"Found {len(networks_found)} networks.")

    results_payload = {
        "type": "wifi_strength_analyzer_results",
        "networks": []
    }

    for ssid, bssid, channel, rssi, authmode, hidden in networks_found:
        results_payload["networks"].append({
            "ssid": ssid.decode('utf-8', 'ignore'),
            "rssi": rssi
        })

    # Sort the networks by signal strength (strongest first)
    results_payload["networks"].sort(key=lambda x: x["rssi"], reverse=True)

    print("--- Scan Complete ---")
    print("RESULT:" + ujson.dumps(results_payload))

# --- Main execution of this script ---
try:
    analyze_wifi_strength()
except Exception as e:
    print(f"Script Error: {e}")
