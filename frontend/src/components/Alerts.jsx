import React, { useEffect, useState } from 'react';
import { dashboardApi } from '../services/api';
import { AlertOctagon, CheckCircle2, Bell } from 'lucide-react';

export default function Alerts() {
    const [alerts, setAlerts] = useState([]);

    const fetchAlerts = async () => {
        try {
            const res = await dashboardApi.getAlerts();
            setAlerts(res.data);
        } catch (e) {
            console.error(e);
        }
    };

    useEffect(() => {
        fetchAlerts();
        const interval = setInterval(fetchAlerts, 2000);
        return () => clearInterval(interval);
    }, []);

    const handleAcknowledge = async (id) => {
        await dashboardApi.acknowledgeAlert(id);
        // In simulation, we might just remove it from UI locally or fetch again
        // Assuming backend stateless ack for now, we just remove local
        setAlerts(prev => prev.filter(a => a.id !== id));
    };

    return (
        <div className="space-y-6">
            <div className="flex items-center justify-between">
                <h2 className="text-2xl font-bold flex items-center gap-3">
                    <Bell className="text-slate-100" /> Security Alerts
                </h2>
                <span className="text-slate-500 text-sm">{alerts.length} unacknowledged</span>
            </div>

            <div className="grid gap-4">
                {alerts.length === 0 ? (
                    <div className="p-12 text-center border border-dashed border-slate-700 rounded-lg text-slate-500">
                        No active alerts
                    </div>
                ) : (
                    alerts.map((alert, i) => (
                        <div key={i} className="bg-[#1e293b] rounded-lg border border-slate-700 p-6 flex items-start justify-between shadow-sm hover:border-slate-600 transition-all">
                            <div className="space-y-3">
                                <div className="flex items-center gap-3">
                                    <span className={`px-2 py-0.5 rounded textxs font-bold tracking-wider uppercase ${alert.severity === 'high' ? 'bg-red-500/20 text-red-500' : 'bg-yellow-500/20 text-yellow-500'
                                        }`}>
                                        {alert.severity}
                                    </span>
                                    <span className="text-lg font-bold text-white tracking-wide uppercase">{alert.attack_type}</span>
                                </div>
                                <p className="text-slate-300 text-lg">{alert.message}</p>
                                <div className="flex flex-col gap-1 text-sm text-slate-500">
                                    <span className="font-mono">Source IP: <span className="text-slate-400">{alert.source_ip}</span></span>
                                    <span>{new Date(alert.timestamp).toLocaleString()}</span>
                                </div>
                            </div>
                            <button onClick={() => handleAcknowledge(alert.id)} className="bg-cyan-500 hover:bg-cyan-600 text-black font-semibold px-6 py-2 rounded-md flex items-center gap-2 transition-colors">
                                <CheckCircle2 size={18} />
                                Acknowledge
                            </button>
                        </div>
                    ))
                )}
            </div>
        </div>
    );
}
