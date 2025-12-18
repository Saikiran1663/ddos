import asyncio
import random
from typing import List, Dict
from app.schemas.traffic import TrafficStats

class TrafficGenerator:
    """
    Generates background 'clean' traffic stats to make the dashboard alive.
    """
    def __init__(self):
        self.base_pps = 500
        self.base_bps = 1024 * 50  # 50 KB/s
        self.active_conns = 100

    def get_current_stats(self) -> TrafficStats:
        # Add some jitter
        pps = max(0, self.base_pps + random.randint(-50, 50))
        bps = max(0, self.base_bps + random.randint(-1000, 2000))
        conns = max(0, self.active_conns + random.randint(-10, 10))
        
        return TrafficStats(
            timestamp=asyncio.get_event_loop().time(),
            pps=pps,
            bps=bps,
            active_connections=conns,
            dropped_packets=0
        )

    async def generate_packet_batch(self, size: int = 10) -> List[Dict]:
        """
        Generates a batch of mock raw packets (dictionaries) for the detection engine.
        """
        packets = []
        for _ in range(size):
            packets.append({
                "src_ip": f"192.168.1.{random.randint(50, 200)}",  # Internal/Safe IPs
                "dest_ip": "192.168.1.10",
                "len": random.randint(64, 1500),
                "proto": "TCP"
            })
        return packets

traffic_generator = TrafficGenerator()
