from fastapi import APIRouter
from typing import List
from app.schemas.traffic import AlertEvent
from app.adapters.suricata_adapter import suricata_adapter

router = APIRouter()

@router.get("", response_model=List[AlertEvent])
async def get_alerts():
    return suricata_adapter.get_alerts()

@router.post("/alerts/{alert_id}/acknowledge")
async def acknowledge_alert(alert_id: str):
    # In a real app, mark as read in DB. 
    # For now, we just return success to satisfy the UI.
    return {"status": "acknowledged", "id": alert_id}
