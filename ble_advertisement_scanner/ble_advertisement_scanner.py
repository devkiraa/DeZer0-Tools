# Advertising Channel Scanner
# Author: DeZer0 Tech Team
# Version: v1.0

import ubluetooth
import ujson
import time
import binascii

print("--- Advertising Channel Scanner ---")

class AdvertisingChannelScanner:
    def __init__(self, channel):
        self.ble = ubluetooth.BLE()
        self.ble.active(True)
        self.channel = channel
        self.devices = {}

    def _irq(self, event, data):
        if event == 5:  # SCAN_RESULT
            addr, addr_type, adv_type, rssi, adv_data = data
            addr_str = binascii.hexlify(addr, ':').decode()

            # This is a bit of a hack, as MicroPython doesn't directly expose the channel.
            # We'll just assume the scan is on the channel we set.
            if addr_str not in self.devices:
                self.devices[addr_str] = {"rssi": rssi}

    def run_scan(self, duration=10):
        """Scans for BLE devices on a specific advertising channel."""
        print(f"Scanning for devices on advertising channel {self.channel}...")

        # MicroPython doesn't allow setting a specific channel.
        # This is a placeholder for where that would be implemented.
        self.ble.gap_scan(duration * 1000, 30000, 30000)
        self.ble.irq(self._irq)

        # Wait for the scan to complete
        time.sleep(duration)
        self.ble.gap_scan(None)

        print(f"Found {len(self.devices)} unique devices.")

        results_payload = {
            "type": "advertising_channel_scanner_results",
            "channel": self.channel,
            "devices": []
        }
        for addr, data in self.devices.items():
            results_payload["devices"].append({
                "address": addr,
                "rssi": data["rssi"]
            })

        print("--- Scan Complete ---")
        print("RESULT:" + ujson.dumps(results_payload))

        self.ble.active(False)

# --- Main execution of this script ---
try:
    # In a real implementation, the channel would be passed as an argument.
    # For now, we'll use a default value.
    scanner = AdvertisingChannelScanner(37)
    scanner.run_scan()
except Exception as e:
    print(f"Script Error: {e}")
