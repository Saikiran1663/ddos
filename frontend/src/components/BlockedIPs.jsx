import React, { useEffect, useState } from 'react';
import { dashboardApi } from '../services/api';
import { Ban, X, Plus } from 'lucide-react';

export default function BlockedIPs() {
    const [blocked, setBlocked] = useState({ firewall: [], fail2ban: [], ebpf_xdp_drops: {} });

    const fetchBlocked = async () => {
        try {
            const res = await dashboardApi.getBlockedIPs();
            setBlocked(res.data);
        } catch (e) { }
    };

    useEffect(() => {
        fetchBlocked();
        const interval = setInterval(fetchBlocked, 2000);
        return () => clearInterval(interval);
    }, []);

    const handleUnblock = async (ip) => {
        if (confirm(`Unblock ${ip}?`)) {
            await dashboardApi.unblockIP(ip);
            fetchBlocked();
        }
    };

    const handleAddBlock = async () => {
        const ip = prompt("Enter IP to block:");
        if (ip) {
            await dashboardApi.blockIP(ip, "Manual Block");
            fetchBlocked();
        }
    };

    // Combine and normalize data
    const allBlocked = [
        ...blocked.firewall.map(r => ({
            ip: r.ip,
            source: 'Firewall',
            reason: r.reason,
            expires: 'Permanent',
            added: 'Manual/Auto'
        })),
        ...blocked.fail2ban.map(ip => ({
            ip,
            source: 'Fail2Ban',
            reason: 'Auth/App Abuse',
            expires: '1h',
            added: 'Auto'
        }))
    ];

    return (
        <div className="space-y-6">
            <div className="flex items-center justify-between">
                <h2 className="text-2xl font-bold flex items-center gap-3">
                    <Ban className="text-slate-100" /> Blocked IP Addresses
                </h2>
                <button onClick={handleAddBlock} className="bg-cyan-500 hover:bg-cyan-600 text-black font-semibold px-4 py-2 rounded-md flex items-center gap-2">
                    <Plus size={18} /> Add Block
                </button>
            </div>

            <div className="grid gap-4">
                {allBlocked.length === 0 ? (
                    <div className="p-12 text-center border border-dashed border-slate-700 rounded-lg text-slate-500">
                        No active blocks
                    </div>
                ) : (
                    allBlocked.map((item, i) => (
                        <div key={i} className="bg-[#1e293b] rounded-lg border border-slate-700 p-6 flex items-center justify-between shadow-sm hover:border-slate-600 transition-all">
                            <div className="space-y-2">
                                <div className="flex items-center gap-3">
                                    <span className="text-xl font-mono font-bold text-white">{item.ip}</span>
                                    <span className="bg-orange-500/20 text-orange-500 text-xs font-bold px-2 py-0.5 rounded uppercase tracking-wider">Active</span>
                                </div>
                                <div className="text-slate-400">
                                    Reason: <span className="text-slate-300">{item.reason}</span>
                                </div>
                                <div className="text-xs text-slate-500 flex gap-4">
                                    <span>Source: {item.source}</span>
                                </div>
                            </div>
                            <button onClick={() => handleUnblock(item.ip)} className="bg-red-600 hover:bg-red-700 text-white font-medium px-4 py-2 rounded-md flex items-center gap-2 transition-colors">
                                <X size={18} />
                                Unblock
                            </button>
                        </div>
                    ))
                )}
            </div>
        </div>
    );
}
