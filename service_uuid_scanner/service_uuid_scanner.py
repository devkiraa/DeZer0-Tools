# Service UUID Scanner
# Author: DeZer0 Tech Team
# Version: v1.0

import ubluetooth
import ujson
import time
import binascii

print("--- Service UUID Scanner ---")

class ServiceUUIDScanner:
    def __init__(self, target_uuid):
        self.ble = ubluetooth.BLE()
        self.ble.active(True)
        self.target_uuid = ubluetooth.UUID(target_uuid)
        self.found_devices = []

    def _irq(self, event, data):
        if event == 5:  # SCAN_RESULT
            addr, addr_type, adv_type, rssi, adv_data = data

            # Check for the target UUID in the advertisement data
            if self._adv_contains_uuid(adv_data, self.target_uuid):
                addr_str = binascii.hexlify(addr, ':').decode()
                if addr_str not in [d["address"] for d in self.found_devices]:
                    self.found_devices.append({"address": addr_str, "rssi": rssi})
                    print(f"Found device with UUID {self.target_uuid}: {addr_str}")

    def _adv_contains_uuid(self, adv_data, uuid):
        i = 0
        while i + 1 < len(adv_data):
            length = adv_data[i]
            if length == 0:
                break
            type = adv_data[i+1]
            if type in (0x02, 0x03) and uuid.data in adv_data[i+2:i+2+length-1]: # Incomplete/Complete list of 16-bit UUIDs
                return True
            if type in (0x06, 0x07) and uuid.data in adv_data[i+2:i+2+length-1]: # Incomplete/Complete list of 128-bit UUIDs
                return True
            i += length + 1
        return False

    def run_scan(self, duration=10):
        """Scans for BLE devices with a specific service UUID."""
        print(f"Scanning for devices with service UUID: {self.target_uuid}...")
        self.ble.gap_scan(duration * 1000, 30000, 30000)
        self.ble.irq(self._irq)

        # Wait for the scan to complete
        time.sleep(duration)
        self.ble.gap_scan(None)

        print(f"Found {len(self.found_devices)} devices with the target UUID.")

        results_payload = {
            "type": "service_uuid_scanner_results",
            "target_uuid": str(self.target_uuid),
            "devices": self.found_devices
        }

        print("--- Scan Complete ---")
        print("RESULT:" + ujson.dumps(results_payload))

        self.ble.active(False)

# --- Main execution of this script ---
try:
    with open('config.json', 'r') as f:
        config = ujson.load(f)

    uuid_str = config.get("uuid", "0x180D")
    uuid = int(uuid_str, 16)
    scanner = ServiceUUIDScanner(uuid)
    scanner.run_scan()

except OSError:
    print("No config.json file found, using default values.")
    scanner = ServiceUUIDScanner(0x180D)
    scanner.run_scan()

except Exception as e:
    print(f"Script Error: {e}")
