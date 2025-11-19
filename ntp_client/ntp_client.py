# NTP Client
# Author: DeZer0 Tech Team
# Version: v1.0

import ntptime
import ujson
import time
import network

print("--- NTP Client ---")

def get_ntp_time(ssid, password):
    """
    Gets the current time from an NTP server.
    """
    sta_if = network.WLAN(network.STA_IF)
    if not sta_if.isconnected():
        print("Connecting to WiFi...")
        sta_if.active(True)
        sta_if.connect(ssid, password)
        while not sta_if.isconnected():
            pass

    print("Getting NTP time...")
    ntptime.settime()
    current_time = time.localtime()

    results_payload = {
        "type": "ntp_client_results",
        "year": current_time[0],
        "month": current_time[1],
        "day": current_time[2],
        "hour": current_time[3],
        "minute": current_time[4],
        "second": current_time[5]
    }

    print("--- Time Acquired ---")
    print("RESULT:" + ujson.dumps(results_payload))

# --- Main execution of this script ---
try:
    with open('config.json', 'r') as f:
        config = ujson.load(f)

    ssid = config.get("ssid")
    password = config.get("password")

    if ssid and password:
        get_ntp_time(ssid, password)
    else:
        print("Error: Wi-Fi credentials not provided in config.json")

except OSError:
    print("No config.json file found.")

except Exception as e:
    print(f"Script Error: {e}")
