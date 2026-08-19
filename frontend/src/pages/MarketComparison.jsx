import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend } from 'recharts';

const MarketComparison = () => {
  const [data, setData] = useState([]);
  
  useEffect(() => {
    axios.get('http://127.0.0.1:8000/api/market').then(res => setData(res.data));
  }, []);

  return (
    <div className="animate-fade-in">
      <div className="header-title">
        <span style={{ fontWeight: '800' }}>Market Comparison</span> 
        <span style={{ color: 'var(--text-secondary)', fontWeight: '400', fontSize: '18px' }}>/ Payment Methods</span>
      </div>
      <div className="glass-card" style={{ height: '500px', padding: '24px' }}>
        <h3 style={{ fontSize: '18px', marginBottom: '20px', fontWeight: '600' }}>UPI vs Credit/Debit Cards</h3>
        <ResponsiveContainer width="100%" height="90%">
          <AreaChart data={data} margin={{ top: 10, right: 30, left: 0, bottom: 0 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" vertical={false} />
            <XAxis dataKey="date" stroke="var(--text-secondary)" />
            <YAxis stroke="var(--text-secondary)" />
            <Tooltip contentStyle={{ background: 'var(--bg-tertiary)', border: 'none' }} />
            <Legend />
            <Area type="monotone" dataKey="UPI" stackId="1" stroke="#3b82f6" fill="#3b82f6" opacity={0.8} />
            <Area type="monotone" dataKey="Credit Card" stackId="1" stroke="#8b5cf6" fill="#8b5cf6" opacity={0.6} />
            <Area type="monotone" dataKey="Debit Card" stackId="1" stroke="#10b981" fill="#10b981" opacity={0.4} />
          </AreaChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
};
export default MarketComparison;
