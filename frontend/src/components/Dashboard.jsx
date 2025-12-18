import React, { useEffect, useState } from 'react';
import { trafficSocket } from '../services/websocket';
import { dashboardApi } from '../services/api';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { Shield, ShieldAlert, Activity, Lock, Play, Square } from 'lucide-react';
import Alerts from './Alerts';
import BlockedIPs from './BlockedIPs';

const StatCard = ({ title, value, subtext, icon: Icon, color }) => (
    <div className="bg-soc-panel p-6 rounded-lg border border-gray-800 hover:border-gray-700 transition-colors">
        <div className="flex items-center justify-between mb-2">
            <span className="text-gray-400 text-sm font-medium">{title}</span>
            <Icon size={20} className={color} />
        </div>
        <div className="text-3xl font-bold mb-1">{value}</div>
        <div className="text-xs text-gray-500">{subtext}</div>
    </div>
);

export default function Dashboard() {
    const [stats, setStats] = useState({ pps: 0, bps: 0, active_connections: 0, dropped_packets: 0 });
    const [trafficHistory, setTrafficHistory] = useState([]);
    const [simStatus, setSimStatus] = useState({ running: false, active_attack: null });

    useEffect(() => {
        // WebSocket Subscription
        trafficSocket.connect();
        const unsub = trafficSocket.subscribe((data) => {
            setStats(data);
            setTrafficHistory(prev => [...prev.slice(-30), { ...data, time: new Date().toLocaleTimeString() }]);
        });

        // Poll Simulation Status
        const statusInterval = setInterval(async () => {
            try {
                const res = await dashboardApi.getStatus();
                setSimStatus(res.data);
            } catch (e) { console.error("API Error", e); }
        }, 2000);

        return () => {
            unsub();
            clearInterval(statusInterval);
        };
    }, []);

    const handleSimulate = async (type) => {
        if (simStatus.running) {
            await dashboardApi.stopAttack();
        } else {
            await dashboardApi.startAttack(type, 80); // Default intensity 80
        }
        // Optimistic update
        const res = await dashboardApi.getStatus();
        setSimStatus(res.data);
    };

    return (
        <div className="space-y-6">
            {/* Simulation Controls */}
            <div className="bg-soc-panel p-4 rounded-lg border border-gray-800 flex items-center justify-between">
                <div>
                    <h2 className="text-lg font-bold">Attack Simulation Control</h2>
                    <p className="text-sm text-gray-400">Inject simulated DDoS traffic patterns into the detection engine.</p>
                </div>
                <div className="flex gap-2">
                    {['UDP_FLOOD', 'SYN_FLOOD', 'HTTP_FLOOD'].map(type => (
                        <button
                            key={type}
                            onClick={() => handleSimulate(type)}
                            disabled={simStatus.running && simStatus.active_attack?.type !== type}
                            className={`px-4 py-2 rounded font-bold text-sm flex items-center gap-2 transition-all ${simStatus.running && simStatus.active_attack?.type === type
                                ? 'bg-red-500/20 text-red-500 border border-red-500'
                                : 'bg-gray-800 hover:bg-gray-700 text-gray-300 border border-gray-700'
                                } disabled:opacity-50 disabled:cursor-not-allowed`}
                        >
                            {simStatus.running && simStatus.active_attack?.type === type ? <Square size={16} fill="currentColor" /> : <Play size={16} />}
                            {type.replace('_', ' ')}
                        </button>
                    ))}
                </div>
            </div>

            {/* Stats Grid */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
                <StatCard title="PACKET RATE" value={`${stats.pps.toLocaleString()} pps`} subtext="Inbound Traffic" icon={Activity} color="text-blue-500" />
                <StatCard title="BANDWIDTH" value={`${(stats.bps / 1024 / 1024).toFixed(2)} Mbps`} subtext="Throughput" icon={Activity} color="text-purple-500" />
                <StatCard title="ACTIVE CONNS" value={stats.active_connections} subtext="Concurrent Sessions" icon={Shield} color="text-green-500" />
                <StatCard title="BLOCKED EVENTS" value={stats.active_connections > 500 ? "HIGH" : "LOW"} subtext="Threat Level" icon={ShieldAlert} color="text-red-500" />
            </div>

            {/* Main Content Area */}
            <div className="grid grid-cols-1 gap-6">
                {/* Full traffic Chart */}
                <div className="bg-[#1e293b] p-6 rounded-lg border border-slate-700 h-[500px]">
                    <h3 className="text-lg font-bold mb-6 flex items-center gap-2 text-white"><Activity size={20} className="text-blue-500" /> Real-time Traffic Analysis</h3>
                    <div className="h-[400px] w-full">
                        <ResponsiveContainer width="100%" height="100%">
                            <LineChart data={trafficHistory}>
                                <CartesianGrid strokeDasharray="3 3" stroke="#334155" vertical={false} />
                                <XAxis dataKey="time" stroke="#64748b" fontSize={12} tickLine={false} axisLine={false} />
                                <YAxis stroke="#64748b" fontSize={12} tickLine={false} axisLine={false} />
                                <Tooltip
                                    contentStyle={{ backgroundColor: '#0f172a', borderColor: '#334155', color: '#f8fafc' }}
                                    itemStyle={{ color: '#e2e8f0' }}
                                />
                                <Line type="monotone" dataKey="pps" stroke="#3b82f6" strokeWidth={3} dot={false} activeDot={{ r: 6, fill: "#3b82f6" }} animationDuration={500} />
                            </LineChart>
                        </ResponsiveContainer>
                    </div>
                </div>
            </div>
        </div>
    );
}
