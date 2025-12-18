import logging
from typing import List, Dict

logger = logging.getLogger(__name__)

class FirewallAdapter:
    """
    Simulates a Linux Firewall (nftables/iptables).
    In simulation mode, this maintains an in-memory rule set.
    """
    def __init__(self):
        self.rules: List[Dict] = []
        self.persistence_file = "data/firewall_rules.json"
        self._load_rules()
        logger.info("FirewallAdapter (Simulated) initialized with persistence.")

    def _load_rules(self):
        import json
        try:
            with open(self.persistence_file, "r") as f:
                self.rules = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self.rules = []

    def _save_rules(self):
        import json
        try:
            with open(self.persistence_file, "w") as f:
                json.dump(self.rules, f, indent=2)
        except Exception as e:
            logger.error(f"Failed to save firewall rules: {e}")

    async def add_rule(self, ip: str, action: str = "DROP", reason: str = "") -> bool:
        """
        Simulate adding a firewall rule to block an IP.
        """
        rule = {
            "ip": ip,
            "action": action,
            "reason": reason,
            "active": True
        }
        
        # Check if already exists
        for r in self.rules:
            if r["ip"] == ip and r["active"]:
                return False

        self.rules.append(rule)
        self._save_rules()
        logger.info(f"[SIMULATION] FIREWALL: Added rule {action} for {ip} (Reason: {reason})")
        return True

    async def remove_rule(self, ip: str) -> bool:
        """
        Simulate removing a firewall rule.
        """
        for r in self.rules:
            if r["ip"] == ip and r["active"]:
                r["active"] = False
                self._save_rules()
                logger.info(f"[SIMULATION] FIREWALL: Removed rule for {ip}")
                return True
        return False

    async def get_active_rules(self) -> List[Dict]:
        return [r for r in self.rules if r["active"]]

# Singleton instance
firewall_adapter = FirewallAdapter()
