# Device Tracker
# Author: DeZer0 Tech Team
# Version: v1.0

import ubluetooth
import ujson
import time
import binascii

print("--- Device Tracker ---")

class DeviceTracker:
    def __init__(self, target_address):
        self.ble = ubluetooth.BLE()
        self.ble.active(True)
        self.target_address = target_address
        self.found = False
        self.rssi = None

    def _irq(self, event, data):
        if event == 5:  # SCAN_RESULT
            addr, addr_type, adv_type, rssi, adv_data = data
            addr_str = binascii.hexlify(addr, ':').decode()

            if addr_str.lower() == self.target_address.lower():
                self.found = True
                self.rssi = rssi
                print(f"Found target device {self.target_address} with RSSI: {self.rssi}")
                self.ble.gap_scan(None) # Stop scanning once found

    def run_scan(self, duration=10):
        """Scans for a specific BLE device and reports its RSSI."""
        print(f"Scanning for device with address: {self.target_address}...")
        self.ble.gap_scan(duration * 1000, 30000, 30000)
        self.ble.irq(self._irq)

        start_time = time.time()
        while not self.found and time.time() - start_time < duration:
            time.sleep_ms(100)

        self.ble.gap_scan(None)

        results_payload = {
            "type": "device_tracker_results",
            "target_address": self.target_address,
            "found": self.found,
            "rssi": self.rssi
        }

        print("--- Scan Complete ---")
        print("RESULT:" + ujson.dumps(results_payload))

        self.ble.active(False)

# --- Main execution of this script ---
try:
    with open('config.json', 'r') as f:
        config = ujson.load(f)

    target_address = config.get("target_address", "00:00:00:00:00:00")
    tracker = DeviceTracker(target_address)
    tracker.run_scan()

except OSError:
    print("No config.json file found, using default values.")
    tracker = DeviceTracker("00:00:00:00:00:00")
    tracker.run_scan()

except Exception as e:
    print(f"Script Error: {e}")
