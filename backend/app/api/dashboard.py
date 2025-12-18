from fastapi import APIRouter
from pydantic import BaseModel
from app.simulation.attack_simulator import attack_simulator

router = APIRouter()

class AttackRequest(BaseModel):
    type: str  # UDP_FLOOD, SYN_FLOOD, HTTP_FLOOD
    intensity: int  # 1-100

@router.post("/simulation/start")
async def start_simulation(request: AttackRequest):
    await attack_simulator.start_attack(request.type, request.intensity)
    return {"status": "started", "type": request.type, "intensity": request.intensity}

@router.post("/simulation/stop")
async def stop_simulation():
    await attack_simulator.stop_attack()
    return {"status": "stopped"}

@router.get("/simulation/status")
async def get_status():
    return {
        "running": attack_simulator.running,
        "active_attack": attack_simulator.active_attack
    }
