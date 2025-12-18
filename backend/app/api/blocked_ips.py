from fastapi import APIRouter
from app.adapters.firewall_adapter import firewall_adapter
from app.adapters.ebpf_adapter import ebpf_adapter
from app.adapters.fail2ban_adapter import fail2ban_adapter

router = APIRouter()

@router.get("")
async def get_blocked_ips():
    """
    Consolidated view of all blocked IPs from various engines.
    """
    firewall_rules = await firewall_adapter.get_active_rules()
    fail2ban_ips = await fail2ban_adapter.get_banned_ips()
    ebpf_stats = await ebpf_adapter.get_stats()
    
    return {
        "firewall": firewall_rules,
        "fail2ban": fail2ban_ips,
        "ebpf_xdp_drops": ebpf_stats
    }

from pydantic import BaseModel

class BlockRequest(BaseModel):
    ip: str
    reason: str = "Manual Block"

@router.post("")
async def block_ip(req: BlockRequest):
    success = await firewall_adapter.add_rule(req.ip, action="DROP", reason=req.reason)
    return {"status": "blocked" if success else "already_blocked", "ip": req.ip}

@router.delete("/{ip}")
async def unblock_ip(ip: str):
    # Try unblocking from all adapters
    fw_removed = await firewall_adapter.remove_rule(ip)
    f2b_removed = await fail2ban_adapter.unban_ip(ip)
    
    if fw_removed or f2b_removed:
        return {"status": "unblocked", "ip": ip}
    return {"status": "not_found", "ip": ip}
