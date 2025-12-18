import logging
from typing import List, Dict, Set
from datetime import datetime

logger = logging.getLogger(__name__)

class Fail2BanAdapter:
    """
    Simulates Fail2Ban logic.
    Tracks failed attempts and bans IPs via the FirewallAdapter.
    """
    def __init__(self):
        self.banned_ips: Set[str] = set()
        self.jail_name = "simulated-ddos-jail"
        self.persistence_file = "data/fail2ban.json"
        self._load_bans()
        logger.info("Fail2BanAdapter (Simulated) initialized with persistence.")

    def _load_bans(self):
        import json
        try:
            with open(self.persistence_file, "r") as f:
                data = json.load(f)
                self.banned_ips = set(data)
        except (FileNotFoundError, json.JSONDecodeError):
            self.banned_ips = set()

    def _save_bans(self):
        import json
        try:
            with open(self.persistence_file, "w") as f:
                json.dump(list(self.banned_ips), f, indent=2)
        except Exception as e:
            logger.error(f"Failed to save fail2ban bans: {e}")

    async def ban_ip(self, ip: str, duration: int = 3600):
        """
        Simulate banning an IP.
        """
        if ip in self.banned_ips:
            return
        
        self.banned_ips.add(ip)
        self._save_bans()
        logger.info(f"[SIMULATION] FAIL2BAN: Banned {ip} in jail '{self.jail_name}' for {duration}s")

    async def unban_ip(self, ip: str):
        if ip in self.banned_ips:
            self.banned_ips.remove(ip)
            self._save_bans()
            logger.info(f"[SIMULATION] FAIL2BAN: Unbanned {ip}")

    async def get_banned_ips(self) -> List[str]:
        return list(self.banned_ips)

fail2ban_adapter = Fail2BanAdapter()
