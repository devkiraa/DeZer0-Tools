# UART Sniffer
# Author: DeZer0 Tech Team
# Version: v1.0

from machine import UART
import ujson
import time

print("--- UART Sniffer ---")

def sniff_uart(uart_port, baud_rate):
    """
    Reads data from a UART port and prints it to the console.
    """
    uart = UART(uart_port, baud_rate)
    uart.init(baud_rate, bits=8, parity=None, stop=1, timeout=1000)

    print(f"Sniffing on UART port {uart_port} at {baud_rate} baud...")

    # Sniff for 10 seconds
    start_time = time.time()
    captured_data = ""
    while time.time() - start_time < 10:
        if uart.any():
            data = uart.read()
            captured_data += data.decode('utf-8', 'ignore')

    results_payload = {
        "type": "uart_sniffer_results",
        "uart_port": uart_port,
        "baud_rate": baud_rate,
        "captured_data": captured_data
    }

    print("--- Sniffing Complete ---")
    print("RESULT:" + ujson.dumps(results_payload))

# --- Main execution of this script ---
try:
    with open('config.json', 'r') as f:
        config = ujson.load(f)

    uart_port = config.get("uart_port", 1)
    baud_rate = config.get("baud_rate", 9600)
    sniff_uart(uart_port, baud_rate)

except OSError:
    print("No config.json file found, using default values.")
    sniff_uart(1, 9600)

except Exception as e:
    print(f"Script Error: {e}")
