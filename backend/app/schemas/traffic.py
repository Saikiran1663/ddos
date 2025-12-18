from pydantic import BaseModel
from typing import List, Optional

class TrafficStats(BaseModel):
    timestamp: float
    pps: int
    bps: int
    active_connections: int
    dropped_packets: int

class AttackConfig(BaseModel):
    type: str  # UDP, SYN, HTTP
    target_ip: str
    strength: int  # 1-100
    duration: int  # seconds

class AlertEvent(BaseModel):
    id: str
    timestamp: str
    severity: str
    message: str
    source_ip: str
    attack_type: str
