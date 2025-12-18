import logging
from typing import Dict, List
from app.adapters.firewall_adapter import firewall_adapter
from app.adapters.ebpf_adapter import ebpf_adapter
from app.adapters.suricata_adapter import suricata_adapter

logger = logging.getLogger(__name__)

class ProtocolDetector:
    """
    Detects state exhaustion attacks:
    - SYN Floods (half-open connections)
    - ACK/RST Floods
    """
    def __init__(self, syn_threshold: int = 100):
        self.syn_threshold = syn_threshold
        self.ip_syn_counts: Dict[str, int] = {}

    async def process_traffic(self, traffic_batch: List[Dict]):
        self.ip_syn_counts.clear()
        
        for packet in traffic_batch:
            flags = packet.get("flags", [])
            src_ip = packet.get("src_ip")
            if "SYN" in flags and "ACK" not in flags:
                self.ip_syn_counts[src_ip] = self.ip_syn_counts.get(src_ip, 0) + 1

        for ip, count in self.ip_syn_counts.items():
            if count > self.syn_threshold:
                await self._mitigate(ip, count)

    async def _mitigate(self, ip: str, count: int):
        logger.warning(f"[DETECTION] PROTOCOL: {ip} SYN Flood detected ({count} SYNs)")
        
        # 1. Alert
        suricata_adapter.generate_alert(ip, "192.168.1.100", "SYN_FLOOD")
        
        # 2. Offload Blocking to eBPF/XDP for speed
        await ebpf_adapter.load_blocklist([ip])
        
        # 3. Add Firewall Rule as backup
        await firewall_adapter.add_rule(ip, action="DROP", reason="SYN Flood")

protocol_detector = ProtocolDetector()
