import requests
import time
import sys

def trigger_attack():
    try:
        # 1. Start Attack
        print("[TEST] Sending Start Attack command...")
        res = requests.post("http://localhost:8000/api/v1/dashboard/simulation/start", 
                            json={"type": "UDP_FLOOD", "intensity": 50})
        if res.status_code == 200:
            print("[TEST] Attack Started successfully.")
        else:
            print(f"[ERROR] Failed to start attack: {res.text}")
            return

        # 2. Wait for some alerts to generate
        print("[TEST] Waiting 10 seconds for alerts to generate...")
        time.sleep(10)

        # 3. Stop Attack
        print("[TEST] Stopping Attack...")
        requests.post("http://localhost:8000/api/v1/dashboard/simulation/stop")
        print("[TEST] Attack Stopped.")
        
    except Exception as e:
        print(f"[ERROR] Connection failed: {e}")
        print("Make sure the backend is running.")

if __name__ == "__main__":
    trigger_attack()
