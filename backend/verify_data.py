import json
import os
import sys

def check_latest_alert():
    file_path = "data/alerts.json"
    if not os.path.exists(file_path):
        print(f"[ERROR] {file_path} does not exist!")
        return

    try:
        with open(file_path, "r") as f:
            data = json.load(f)
            if len(data) > 0:
                print(f"[SUCCESS] Latest Alert Timestamp: {data[0]['timestamp']}")
                print(f"Total Alerts: {len(data)}")
            else:
                print("File is valid but empty.")
    except Exception as e:
        print(f"[ERROR] Failed to read file: {e}")

if __name__ == "__main__":
    check_latest_alert()
