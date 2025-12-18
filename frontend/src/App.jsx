import { useState } from 'react'
import Dashboard from './components/Dashboard'
import Alerts from './components/Alerts'
import BlockedIPs from './components/BlockedIPs'
import { Shield, LayoutDashboard, Bell, Ban, Activity } from 'lucide-react'

function App() {
    const [activeTab, setActiveTab] = useState('dashboard');

    return (
        <div className="min-h-screen bg-[#0f172a] text-slate-200 font-sans selection:bg-blue-500 selection:text-white">
            {/* Top Banner */}
            <nav className="bg-[#1e293b] border-b border-slate-700 px-6 py-4 flex items-center justify-between shadow-lg">
                <div className="flex items-center gap-4">
                    <Shield className="w-8 h-8 text-blue-500 fill-blue-500/20" />
                    <div>
                        <h1 className="text-xl font-bold text-white tracking-wide">Network Firewall & SOC Platform</h1>
                        <p className="text-xs text-slate-400 font-medium tracking-wider uppercase">Windows Simulation Mode</p>
                    </div>
                </div>
                <div className="flex items-center gap-2">
                    <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
                    <span className="text-sm text-green-500 font-medium">System Online</span>
                </div>
            </nav>

            {/* Navigation Tabs */}
            <div className="bg-[#1e293b] border-b border-slate-700 px-6">
                <div className="flex gap-8">
                    <NavTab icon={LayoutDashboard} label="Dashboard" id="dashboard" active={activeTab} onClick={setActiveTab} />
                    <NavTab icon={Bell} label="Alerts" id="alerts" active={activeTab} onClick={setActiveTab} />
                    <NavTab icon={Ban} label="Blocked IPs" id="blocked" active={activeTab} onClick={setActiveTab} />
                    <NavTab icon={Activity} label="System Health" id="health" active={activeTab} onClick={setActiveTab} />
                </div>
            </div>

            {/* Main Content */}
            <main className="max-w-7xl mx-auto p-6">
                {activeTab === 'dashboard' && <Dashboard />}
                {activeTab === 'alerts' && <Alerts />}
                {activeTab === 'blocked' && <BlockedIPs />}
                {activeTab === 'health' && (
                    <div className="flex flex-col items-center justify-center h-[60vh] text-slate-500">
                        <Activity size={48} className="mb-4 text-slate-600" />
                        <h2 className="text-xl font-medium">System Health Monitoring</h2>
                        <p>All subsystems operational.</p>
                    </div>
                )}
            </main>
        </div>
    )
}

const NavTab = ({ icon: Icon, label, id, active, onClick }) => (
    <button
        onClick={() => onClick(id)}
        className={`flex items-center gap-2 py-4 border-b-2 text-sm font-medium transition-colors ${active === id
                ? 'border-blue-500 text-blue-400'
                : 'border-transparent text-slate-400 hover:text-slate-200'
            }`}
    >
        <Icon size={18} />
        {label}
    </button>
)

export default App
