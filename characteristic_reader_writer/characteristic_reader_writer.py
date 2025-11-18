# Characteristic Reader/Writer
# Author: DeZer0 Tech Team
# Version: v1.0

import ubluetooth
import ujson
import time
import binascii

print("--- Characteristic Reader/Writer ---")

class CharacteristicReaderWriter:
    def __init__(self, target_address, service_uuid, characteristic_uuid):
        self.ble = ubluetooth.BLE()
        self.ble.active(True)
        self.target_address = target_address
        self.service_uuid = ubluetooth.UUID(service_uuid)
        self.characteristic_uuid = ubluetooth.UUID(characteristic_uuid)
        self.conn_handle = None
        self.value_handle = None
        self.read_value = None

    def _irq(self, event, data):
        if event == 7: # PERIPHERAL_CONNECT
            self.conn_handle, addr_type, addr = data
            print(f"Connected to {self.target_address}")
        elif event == 8: # PERIPHERAL_DISCONNECT
            self.conn_handle = None
            print(f"Disconnected from {self.target_address}")
        elif event == 17: # GATT_CHARACTERISTIC_RESULT
            conn_handle, def_handle, value_handle, properties, uuid = data
            if uuid == self.characteristic_uuid:
                self.value_handle = value_handle
        elif event == 20: # GATT_READ_RESULT
            conn_handle, value_handle, char_data = data
            if value_handle == self.value_handle:
                self.read_value = char_data

    def interact(self, write_value=None):
        """Connects to a BLE device and reads or writes to a characteristic."""
        print(f"Connecting to {self.target_address}...")
        try:
            addr_type = 0 # public address
            addr = binascii.unhexlify(self.target_address.replace(':', ''))
            self.ble.gap_connect(addr_type, addr)
            self.ble.irq(self._irq)

            # Wait for connection
            while self.conn_handle is None:
                time.sleep_ms(100)

            self.ble.gattc_discover_characteristics(self.conn_handle, 1, 65535)
            time.sleep(1)

            if self.value_handle:
                if write_value:
                    self.ble.gattc_write(self.conn_handle, self.value_handle, write_value)
                    print(f"Wrote value {write_value} to characteristic {self.characteristic_uuid}")
                else:
                    self.ble.gattc_read(self.conn_handle, self.value_handle)
                    time.sleep(1)
                    print(f"Read value {self.read_value} from characteristic {self.characteristic_uuid}")

            self.ble.gap_disconnect(self.conn_handle)

        except Exception as e:
            print(f"Error: {e}")
        finally:
            if self.conn_handle:
                self.ble.gap_disconnect(self.conn_handle)

        results_payload = {
            "type": "characteristic_reader_writer_results",
            "target_address": self.target_address,
            "service_uuid": str(self.service_uuid),
            "characteristic_uuid": str(self.characteristic_uuid),
            "read_value": self.read_value,
            "write_value": write_value
        }

        print("--- Interaction Complete ---")
        print("RESULT:" + ujson.dumps(results_payload))
        self.ble.active(False)

# --- Main execution of this script ---
try:
    with open('config.json', 'r') as f:
        config = ujson.load(f)

    target_address = config.get("target_address")
    service_uuid_str = config.get("service_uuid")
    characteristic_uuid_str = config.get("characteristic_uuid")
    write_value = config.get("write_value")

    if target_address and service_uuid_str and characteristic_uuid_str:
        service_uuid = int(service_uuid_str, 16)
        characteristic_uuid = int(characteristic_uuid_str, 16)

        reader_writer = CharacteristicReaderWriter(target_address, service_uuid, characteristic_uuid)
        reader_writer.interact(write_value)
    else:
        print("Error: Missing required parameters in config.json")

except OSError:
    print("No config.json file found.")

except Exception as e:
    print(f"Script Error: {e}")
