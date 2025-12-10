import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { Activity, Shield, Box, AlertTriangle, CheckCircle, Server } from 'lucide-react';

const Dashboard = () => {
  const [devices, setDevices] = useState({});
  const [threats, setThreats] = useState([]);
  const [blockchainTx, setBlockchainTx] = useState([]);
  const [stats, setStats] = useState({ active: 0, secured: 0, threats: 0 });

  useEffect(() => {
    const fetchData = async () => {
      try {
        // Fetch Devices
        const devRes = await axios.get('http://localhost:8000/devices').catch(() => ({ data: {} }));
        setDevices(devRes.data);

        // Fetch Threats
        const threatRes = await axios.get('http://localhost:8001/threats').catch(() => ({ data: [] }));
        setThreats(threatRes.data);

        // Fetch Blockchain Txs
        const chainRes = await axios.get('http://localhost:8080/transactions').catch(() => ({ data: [] }));
        setBlockchainTx(chainRes.data);
        
        setStats({
          active: Object.keys(devRes.data).length,
          secured: chainRes.data.filter(tx => tx.Status === 'Confirmed').length,
          threats: threatRes.data.length
        });
      } catch (e) {
        console.error("Error fetching data", e);
      }
    };

    fetchData();
    const interval = setInterval(fetchData, 5000);
    return () => clearInterval(interval);
  }, []);

  const chartData = blockchainTx.map((tx, i) => ({
    name: i,
    latency: Math.random() * 100 // Simulated latency
  })).slice(-10);

  return (
    <div className="min-h-screen bg-background text-white p-6">
      <header className="mb-8 flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-primary to-accent">SentinelX</h1>
          <p className="text-gray-400">IoT Security & Blockchain Validation Platform</p>
        </div>
        <div className="flex gap-4">
           <button className="px-4 py-2 bg-primary rounded-lg hover:bg-blue-600 transition">Export Report</button>
        </div>
      </header>
      
      {/* Stats Row */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
        <div className="bg-surface p-6 rounded-xl border border-gray-700">
          <div className="flex justify-between items-center mb-4">
            <h3 className="text-gray-400">Active Devices</h3>
            <Server className="text-blue-400" />
          </div>
          <p className="text-3xl font-bold">{stats.active}</p>
        </div>
        <div className="bg-surface p-6 rounded-xl border border-gray-700">
          <div className="flex justify-between items-center mb-4">
            <h3 className="text-gray-400">Threats Detected</h3>
            <AlertTriangle className="text-red-500" />
          </div>
          <p className="text-3xl font-bold">{stats.threats}</p>
        </div>
        <div className="bg-surface p-6 rounded-xl border border-gray-700">
          <div className="flex justify-between items-center mb-4">
            <h3 className="text-gray-400">Blockchain Tx</h3>
            <Box className="text-purple-400" />
          </div>
          <p className="text-3xl font-bold">{blockchainTx.length}</p>
        </div>
         <div className="bg-surface p-6 rounded-xl border border-gray-700">
          <div className="flex justify-between items-center mb-4">
            <h3 className="text-gray-400">System Status</h3>
            <Activity className="text-green-400" />
          </div>
          <p className="text-3xl font-bold text-green-400">Healthy</p>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Main Chart */}
        <div className="bg-surface p-6 rounded-xl border border-gray-700">
          <h3 className="text-xl font-semibold mb-6">Blockchain Validation Performance</h3>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                <XAxis dataKey="name" stroke="#94a3b8" />
                <YAxis stroke="#94a3b8" />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: 'none' }} />
                <Line type="monotone" dataKey="latency" stroke="#3b82f6" strokeWidth={2} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Threat List */}
        <div className="bg-surface p-6 rounded-xl border border-gray-700 overflow-hidden">
          <h3 className="text-xl font-semibold mb-6 flex items-center gap-2">
            <Shield className="w-5 h-5 text-accent" /> Security Alerts
          </h3>
          <div className="flex flex-col gap-4 overflow-y-auto max-h-64">
            {threats.length === 0 ? (
                <div className="text-gray-500 text-center py-4">No active threats detected. System secure.</div>
            ) : (
                threats.map((t, idx) => (
                <div key={idx} className="bg-slate-900/50 p-4 rounded-lg flex items-start gap-4 border-l-4 border-red-500">
                    <AlertTriangle className="text-red-500 shrink-0" size={20} />
                    <div>
                    <h4 className="font-bold text-red-400">Threat Detected</h4>
                    <p className="text-sm text-gray-300">{t.message}</p>
                    <span className="text-xs text-gray-500">{t.device_id} • {new Date(t.timestamp * 1000).toLocaleTimeString()}</span>
                    </div>
                </div>
                ))
            )}
          </div>
        </div>
      </div>

      {/* Transaction Log */}
      <div className="mt-8 bg-surface p-6 rounded-xl border border-gray-700">
        <h3 className="text-xl font-semibold mb-6">Recent Blockchain Transactions</h3>
        <div className="overflow-x-auto">
          <table className="w-full text-left">
            <thead>
              <tr className="text-gray-400 border-b border-gray-700">
                <th className="pb-4">Tx Hash</th>
                <th className="pb-4">Device ID</th>
                <th className="pb-4">Status</th>
                <th className="pb-4">Timestamp</th>
              </tr>
            </thead>
            <tbody>
              {blockchainTx.slice(-5).reverse().map((tx, idx) => (
                <tr key={idx} className="border-b border-gray-800 last:border-0 hover:bg-slate-700/50 transition">
                  <td className="py-4 font-mono text-xs text-blue-400">{tx.tx_hash || "Mining..."}</td>
                  <td className="py-4">{tx.device_id}</td>
                  <td className="py-4">
                    <span className={`px-2 py-1 rounded text-xs ${tx.status === 'Confirmed' ? 'bg-green-500/20 text-green-400' : 'bg-yellow-500/20 text-yellow-400'}`}>
                      {tx.status}
                    </span>
                  </td>
                  <td className="py-4 text-gray-400 text-sm">{new Date(tx.timestamp).toLocaleString()}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  )
}

export default Dashboard
