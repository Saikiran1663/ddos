import logging
from typing import Dict

logger = logging.getLogger(__name__)

class EBPFAdapter:
    """
    Simulates an eBPF/XDP Kernel Probe.
    Real XDP drops packets at the network driver level.
    This simulation tracks 'dropped' packet counts for visualization.
    """
    def __init__(self):
        self.blocked_ips: Dict[str, int] = {}  # IP -> Dropped Packet Count
        logger.info("EBPFAdapter (Simulated) initialized. XDP mocking enabled.")

    async def load_blocklist(self, ips: list[str]):
        """
        Simulates loading an eBPF map with blocked IPs.
        """
        count = 0
        for ip in ips:
            if ip not in self.blocked_ips:
                self.blocked_ips[ip] = 0
                count += 1
        logger.info(f"[SIMULATION] eBPF: Loaded {count} new IPs into XDP blocklist map.")

    async def record_drop(self, ip: str, packets: int = 1):
        """
        Simulate the kernel dropping packets from a blocked IP.
        """
        if ip in self.blocked_ips:
            self.blocked_ips[ip] += packets
            # In a real system, this happens silently in kernel. 
            # We log occasionally to simulate metric export.
            if self.blocked_ips[ip] % 100 == 0:
                 logger.debug(f"[SIMULATION] XDP: Dropped {self.blocked_ips[ip]} packets from {ip} so far.")

    async def get_stats(self):
        return self.blocked_ips

ebpf_adapter = EBPFAdapter()
