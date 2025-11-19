# GATT Server Explorer
# Author: DeZer0 Tech Team
# Version: v1.0

import ubluetooth
import ujson
import time
import binascii

print("--- GATT Server Explorer ---")

class GATTExplorer:
    def __init__(self, target_address):
        self.ble = ubluetooth.BLE()
        self.ble.active(True)
        self.target_address = target_address
        self.conn_handle = None
        self.services = []

    def _irq(self, event, data):
        if event == 7: # PERIPHERAL_CONNECT
            self.conn_handle, addr_type, addr = data
            print(f"Connected to {self.target_address}")
        elif event == 8: # PERIPHERAL_DISCONNECT
            self.conn_handle = None
            print(f"Disconnected from {self.target_address}")
        elif event == 16: # GATT_SERVICE_RESULT
            conn_handle, start_handle, end_handle, uuid = data
            self.services.append({"uuid": str(ubluetooth.UUID(uuid)), "characteristics": []})
        elif event == 17: # GATT_CHARACTERISTIC_RESULT
            conn_handle, def_handle, value_handle, properties, uuid = data
            if self.services:
                self.services[-1]["characteristics"].append({"uuid": str(ubluetooth.UUID(uuid)), "properties": properties})
        elif event == 18: # GATT_DESCRIPTOR_RESULT
            pass
        elif event == 20: # GATT_READ_RESULT
            pass

    def explore(self):
        """Connects to a BLE device and explores its GATT server."""
        print(f"Connecting to {self.target_address}...")
        try:
            addr_type = 0 # public address
            addr = binascii.unhexlify(self.target_address.replace(':', ''))
            self.ble.gap_connect(addr_type, addr)
            self.ble.irq(self._irq)

            # Wait for connection
            while self.conn_handle is None:
                time.sleep_ms(100)

            self.ble.gattc_discover_services(self.conn_handle)
            time.sleep(1)
            self.ble.gattc_discover_characteristics(self.conn_handle, 1, 65535)
            time.sleep(2)

            self.ble.gap_disconnect(self.conn_handle)

        except Exception as e:
            print(f"Error: {e}")
        finally:
            if self.conn_handle:
                self.ble.gap_disconnect(self.conn_handle)

        results_payload = {
            "type": "gatt_server_explorer_results",
            "target_address": self.target_address,
            "services": self.services
        }

        print("--- Exploration Complete ---")
        print("RESULT:" + ujson.dumps(results_payload))
        self.ble.active(False)

# --- Main execution of this script ---
try:
    with open('config.json', 'r') as f:
        config = ujson.load(f)

    target_address = config.get("target_address", "00:00:00:00:00:00")
    explorer = GATTExplorer(target_address)
    explorer.explore()

except OSError:
    print("No config.json file found, using default values.")
    explorer = GATTExplorer("00:00:00:00:00:00")
    explorer.explore()

except Exception as e:
    print(f"Script Error: {e}")
