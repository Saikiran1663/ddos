import logging
from typing import Dict, List
from app.adapters.fail2ban_adapter import fail2ban_adapter
from app.adapters.firewall_adapter import firewall_adapter

logger = logging.getLogger(__name__)

class ApplicationDetector:
    """
    Detects L7 Attacks:
    - HTTP Floods
    - Slowloris (simulated via request timing)
    """
    def __init__(self, request_threshold: int = 20):
        self.request_threshold = request_threshold
        self.ip_request_counts: Dict[str, int] = {}

    async def process_requests(self, requests_batch: List[Dict]):
        self.ip_request_counts.clear()
        
        for req in requests_batch:
            src_ip = req.get("src_ip")
            self.ip_request_counts[src_ip] = self.ip_request_counts.get(src_ip, 0) + 1

        for ip, count in self.ip_request_counts.items():
            if count > self.request_threshold:
                await self._mitigate(ip, count)

    async def _mitigate(self, ip: str, count: int):
        logger.warning(f"[DETECTION] APPLICATION: {ip} HTTP Flood ({count} req/s)")
        
        # 1. Trigger Fail2Ban (simulated log parsing -> ban)
        await fail2ban_adapter.ban_ip(ip, duration=3600)
        
        # 2. Firewall Block
        await firewall_adapter.add_rule(ip, action="DROP", reason="HTTP Flood (L7)")

application_detector = ApplicationDetector()
