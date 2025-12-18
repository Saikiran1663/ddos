from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import asyncio
import logging
from app.simulation.traffic_generator import traffic_generator
from app.simulation.attack_simulator import attack_simulator

router = APIRouter()
logger = logging.getLogger(__name__)

@router.websocket("/ws")
async def traffic_websocket(websocket: WebSocket):
    await websocket.accept()
    logger.info("WebSocket connected")
    try:
        while True:
            # Get background traffic
            stats = traffic_generator.get_current_stats()
            
            # If attack is running, boost the stats
            if attack_simulator.active_attack:
                intensity = attack_simulator.active_attack["intensity"]
                stats.pps += (intensity * 100)
                stats.bps += (intensity * 1024 * 50)
                stats.active_connections += (intensity * 5)
            
            await websocket.send_json(stats.dict())
            await asyncio.sleep(1)
    except WebSocketDisconnect:
        logger.info("WebSocket disconnected")
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
