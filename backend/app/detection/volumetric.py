import logging
from typing import Dict, List
from app.adapters.firewall_adapter import firewall_adapter
from app.adapters.suricata_adapter import suricata_adapter

logger = logging.getLogger(__name__)

class VolumetricDetector:
    """
    Detects high-bandwidth attacks:
    - UDP Floods
    - ICMP Floods
    - DNS Amplification
    """
    def __init__(self, threshold_pps: int = 100):
        self.threshold_pps = threshold_pps
        self.ip_packet_rates: Dict[str, int] = {}
        
    async def process_traffic(self, traffic_batch: List[Dict]):
        """
        Analyze a batch of traffic for volumetric anomalies.
        """
        # Reset counters for this batch (simplified time window)
        self.ip_packet_rates.clear()
        
        for packet in traffic_batch:
            src_ip = packet.get("src_ip")
            if not src_ip: continue
            
            self.ip_packet_rates[src_ip] = self.ip_packet_rates.get(src_ip, 0) + 1
            
        # Check thresholds
        for ip, count in self.ip_packet_rates.items():
            if count > self.threshold_pps:
                await self._mitigate(ip, count)

    async def _mitigate(self, ip: str, pps: int):
        logger.warning(f"[DETECTION] VOLUMETRIC: {ip} exceeded rate limit ({pps} pps)")
        
        # 1. Generate Suricata Alert
        suricata_adapter.generate_alert(ip, "192.168.1.100", "UDP_FLOOD")
        
        # 2. Block via Firewall
        await firewall_adapter.add_rule(ip, action="DROP", reason=f"Volumetric Flood: {pps} pps")

volumetric_detector = VolumetricDetector()
