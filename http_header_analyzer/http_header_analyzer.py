# HTTP Header Analyzer
# Author: DeZer0 Tech Team
# Version: v1.0

import urequests
import ujson

print("--- HTTP Header Analyzer ---")

def analyze_http_headers(url):
    """
    Makes an HTTP GET request to a given URL and displays the response headers.
    """
    try:
        response = urequests.get(url)
        headers = response.headers

        results_payload = {
            "type": "http_header_analyzer_results",
            "url": url,
            "headers": headers
        }

        print("--- Analysis Complete ---")
        print("RESULT:" + ujson.dumps(results_payload))

    except Exception as e:
        print(f"Script Error: {e}")

# --- Main execution of this script ---
try:
    with open('config.json', 'r') as f:
        config = ujson.load(f)

    url = config.get("url", "http://example.com")
    analyze_http_headers(url)

except OSError:
    print("No config.json file found, using default values.")
    analyze_http_headers("http://example.com")

except Exception as e:
    print(f"Script Error: {e}")
