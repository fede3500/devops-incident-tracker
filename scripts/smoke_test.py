import os
import time
import requests

url = os.getenv("APP_URL", "http://127.0.0.1:5001")

for attempt in range(10):
    try:
        response = requests.get(f"{url}/health", timeout=3)

        response.raise_for_status()

        assert response.json()["status"] == "healthy"

        print("Smoke test passed: API is healthy")
        break

    except (requests.RequestException, AssertionError, ValueError):
        print(f"Attempt {attempt + 1}: waiting for API")
        time.sleep(2)

else:
    raise SystemExit("Smoke test failed")
