# GPIO Pin Controller
# Author: DeZer0 Tech Team
# Version: v1.0

from machine import Pin
import ujson
import time

print("--- GPIO Pin Controller ---")

def control_gpio_pin(pin_number):
    """
    Toggles a GPIO pin on and off.
    """
    pin = Pin(pin_number, Pin.OUT)

    print(f"Toggling GPIO pin {pin_number}...")

    # Toggle the pin 5 times
    for i in range(5):
        pin.value(1)
        time.sleep(1)
        pin.value(0)
        time.sleep(1)

    results_payload = {
        "type": "gpio_pin_controller_results",
        "pin_number": pin_number,
        "status": "complete"
    }

    print("--- Toggling Complete ---")
    print("RESULT:" + ujson.dumps(results_payload))

# --- Main execution of this script ---
try:
    with open('config.json', 'r') as f:
        config = ujson.load(f)

    pin_number = config.get("pin_number", 2)
    control_gpio_pin(pin_number)

except OSError:
    print("No config.json file found, using default values.")
    control_gpio_pin(2)

except Exception as e:
    print(f"Script Error: {e}")
