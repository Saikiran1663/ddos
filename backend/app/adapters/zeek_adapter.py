import logging
from typing import Dict
from datetime import datetime

logger = logging.getLogger(__name__)

class ZeekAdapter:
    """
    Simulates Zeek Network Security Monitor.
    Generates 'conn.log' style connection summaries.
    """
    def __init__(self):
        logger.info("ZeekAdapter (Simulated) initialized.")

    def generate_conn_log(self, src_ip: str, dest_ip: str, proto: str, bytes: int) -> Dict:
        """
        Simulate a Zeek connection log entry.
        """
        uid = f"C{datetime.utcnow().timestamp()}"
        return {
            "ts": datetime.utcnow().timestamp(),
            "uid": uid,
            "id.orig_h": src_ip,
            "id.resp_h": dest_ip,
            "proto": proto.lower(),
            "service": "http" if proto == "TCP" else "dns",
            "duration": 0.1,
            "orig_bytes": bytes,
            "resp_bytes": 0,
            "conn_state": "S0" if proto == "TCP" else "SF",
            "history": "S",
            "orig_pkts": 1,
            "resp_pkts": 0
        }

zeek_adapter = ZeekAdapter()
