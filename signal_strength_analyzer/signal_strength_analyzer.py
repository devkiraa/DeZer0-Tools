# Signal Strength Analyzer
# Author: DeZer0 Tech Team
# Version: v1.0

import ubluetooth
import ujson
import time
import binascii

print("--- Signal Strength Analyzer ---")

class SignalStrengthAnalyzer:
    def __init__(self):
        self.ble = ubluetooth.BLE()
        self.ble.active(True)
        self.devices = {}

    def _irq(self, event, data):
        if event == 5:  # SCAN_RESULT
            addr, addr_type, adv_type, rssi, adv_data = data
            addr_str = binascii.hexlify(addr, ':').decode()

            if addr_str not in self.devices:
                self.devices[addr_str] = {"rssi": rssi}

    def run_scan(self, duration=10):
        """Scans for BLE devices and reports their RSSI."""
        print("Scanning for Bluetooth Low Energy devices...")
        self.ble.gap_scan(duration * 1000, 30000, 30000)
        self.ble.irq(self._irq)

        # Wait for the scan to complete
        time.sleep(duration)
        self.ble.gap_scan(None)

        print(f"Found {len(self.devices)} unique devices.")

        results_payload = {
            "type": "signal_strength_analyzer_results",
            "devices": []
        }
        for addr, data in self.devices.items():
            results_payload["devices"].append({
                "address": addr,
                "rssi": data["rssi"]
            })

        # Sort devices by RSSI
        results_payload["devices"].sort(key=lambda x: x["rssi"], reverse=True)

        print("--- Scan Complete ---")
        print("RESULT:" + ujson.dumps(results_payload))

        self.ble.active(False)

# --- Main execution of this script ---
try:
    analyzer = SignalStrengthAnalyzer()
    analyzer.run_scan()
except Exception as e:
    print(f"Script Error: {e}")
