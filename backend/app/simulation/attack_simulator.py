import asyncio
import random
import logging
from typing import List, Dict
from app.simulation.traffic_generator import traffic_generator
from app.detection.volumetric import volumetric_detector
from app.detection.protocol import protocol_detector
from app.detection.application import application_detector

logger = logging.getLogger(__name__)

class AttackSimulator:
    """
    Injects attack patterns into the traffic flow.
    """
    def __init__(self):
        self.active_attack = None
        self.attack_task = None
        self.running = False

    async def start_attack(self, type: str, intensity: int):
        if self.running:
            logger.warning("Attack already in progress")
            return
            
        self.active_attack = {"type": type, "intensity": intensity}
        self.running = True
        self.attack_task = asyncio.create_task(self._attack_loop())
        logger.info(f"[SIMULATION] STARTING {type} ATTACK (Intensity: {intensity})")

    async def stop_attack(self):
        self.running = False
        if self.attack_task:
            await self.attack_task
        self.active_attack = None
        logger.info("[SIMULATION] ATTACK STOPPED")

    async def _attack_loop(self):
        while self.running:
            if not self.active_attack: break
            
            attack_type = self.active_attack["type"]
            intensity = self.active_attack["intensity"]
            
            # Generate Attack Packets
            packets = self._generate_attack_traffic(attack_type, intensity)
            
            # Feed into Detection Engines
            # In a real app, this would be via raw socket sniffing
            if attack_type == "UDP_FLOOD":
                await volumetric_detector.process_traffic(packets)
            elif attack_type == "SYN_FLOOD":
                await protocol_detector.process_traffic(packets)
            elif attack_type == "HTTP_FLOOD":
                await application_detector.process_requests(packets)
                
            await asyncio.sleep(1.0 / (intensity / 10))  # Higher intensity = faster loop

    def _generate_attack_traffic(self, type: str, intensity: int) -> List[Dict]:
        packets = []
        # Add random randomness to simulate real network bursts
        jitter = random.uniform(0.8, 1.5)
        spike = 50 if random.random() > 0.7 else 0
        
        # Intensity now represents "Per Bot" aggression to ensure individual IPs trigger detection
        # Logic: A simplified DDoS where every bot is flooding.
        batch_size = int((intensity * 10 * jitter) + spike)
        
        # Ensure we have at least simulated traffic if intensity > 0
        if intensity > 0 and batch_size < 10:
            batch_size = 10
            
        # Simulated Botnet (5 distinct compromised IPs)
        botnet_ips = ["10.0.0.66", "10.0.0.67", "10.0.0.68", "10.0.0.69", "10.0.0.70"]
        
        for _ in range(batch_size):
            # Select a random bot from the botnet for this packet
            attacker_ip = random.choice(botnet_ips)
        
        for _ in range(batch_size):
            if type == "UDP_FLOOD":
                pkt = {"src_ip": attacker_ip, "len": 1400, "proto": "UDP"}
            elif type == "SYN_FLOOD":
                pkt = {"src_ip": attacker_ip, "flags": ["SYN"], "proto": "TCP"}
            elif type == "HTTP_FLOOD":
                pkt = {"src_ip": attacker_ip, "method": "GET", "url": "/", "proto": "TCP"}
            else:
                pkt = {}
            packets.append(pkt)
        return packets

attack_simulator = AttackSimulator()
