import logging
import json
import random
from datetime import datetime
from typing import Dict, List

logger = logging.getLogger(__name__)

class SuricataAdapter:
    """
    Simulates Suricata IDS log generation (EVE JSON format).
    """
    def __init__(self):
        self.alerts_history: List[Dict] = []
        self.persistence_file = "data/alerts.json"
        self._load_history()
        logger.info("SuricataAdapter (Simulated) initialized with persistence.")

    def _load_history(self):
        try:
            with open(self.persistence_file, "r") as f:
                self.alerts_history = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self.alerts_history = []

    def _save_history(self):
        try:
            with open(self.persistence_file, "w") as f:
                json.dump(self.alerts_history, f, indent=2)
        except Exception as e:
            logger.error(f"Failed to save alerts: {e}")

    def generate_alert(self, src_ip: str, dest_ip: str, attack_type: str) -> Dict:
        """
        Creates a mock Suricata EVE JSON alert.
        """
        severity = 1 if attack_type in ["UDP_FLOOD", "SYN_FLOOD"] else 2
        sig_id = random.randint(2000000, 2099999)
        
        alert = {
            "id": str(sig_id),
            "timestamp": datetime.utcnow().isoformat(),
            "event_type": "alert",
            "src_ip": src_ip,
            "dest_ip": dest_ip,
            "proto": "UDP" if "UDP" in attack_type else "TCP",
            "alert": {
                "action": "allowed",
                "gid": 1,
                "signature_id": sig_id,
                "rev": 1,
                "signature": f"ET DOS Possible {attack_type} Inbound",
                "category": "Attempted Denial of Service",
                "severity": severity
            },
            # Flat fields for easier frontend consumption
            "message": f"ET DOS Possible {attack_type} Inbound",
            "source_ip": src_ip,
            "attack_type": attack_type,
            "severity": "high" if severity == 1 else "medium"
        }
        
        self.alerts_history.insert(0, alert)
        # Keep only last 100
        if len(self.alerts_history) > 100:
            self.alerts_history.pop()
        
        self._save_history()
            
        logger.debug(f"[SIMULATION] SURICATA: Generated Alert {sig_id} for {src_ip}")
        return alert

    def get_alerts(self) -> List[Dict]:
        return self.alerts_history

suricata_adapter = SuricataAdapter()
