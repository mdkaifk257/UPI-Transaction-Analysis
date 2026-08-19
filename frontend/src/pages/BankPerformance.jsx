import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend } from 'recharts';

const BankPerformance = () => {
  const [data, setData] = useState([]);

  useEffect(() => {
    axios.get('http://127.0.0.1:8000/api/bank_performance')
      .then((res) => setData(res.data))
      .catch((err) => console.error('Error loading bank performance:', err));
  }, []);

  return (
    <div className="animate-fade-in">
      <div className="header-title">
        <span style={{ fontWeight: '800' }}>Bank Performance</span>
        <span style={{ color: 'var(--text-secondary)', fontWeight: '400', fontSize: '18px' }}> / UPI Analytics</span>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px' }}>
        <div className="glass-card" style={{ height: '420px', padding: '24px' }}>
          <h3 style={{ fontSize: '18px', marginBottom: '20px', fontWeight: '600' }}>Total Volume by Bank</h3>
          <ResponsiveContainer width="100%" height="85%">
            <BarChart data={data}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" vertical={false} />
              <XAxis dataKey="Bank" stroke="var(--text-secondary)" />
              <YAxis stroke="var(--text-secondary)" tickFormatter={(val) => `₹${(val / 1000000).toFixed(1)}M`} />
              <Tooltip contentStyle={{ background: 'var(--bg-tertiary)', border: '1px solid var(--card-border)' }} formatter={(val) => `₹${val.toLocaleString()}`} />
              <Bar dataKey="volume" fill="#3b82f6" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>

        <div className="glass-card" style={{ height: '420px', padding: '24px' }}>
          <h3 style={{ fontSize: '18px', marginBottom: '20px', fontWeight: '600' }}>Failure Rate by Bank (%)</h3>
          <ResponsiveContainer width="100%" height="85%">
            <BarChart data={data}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" vertical={false} />
              <XAxis dataKey="Bank" stroke="var(--text-secondary)" />
              <YAxis stroke="var(--text-secondary)" unit="%" />
              <Tooltip contentStyle={{ background: 'var(--bg-tertiary)', border: '1px solid var(--card-border)' }} formatter={(val) => `${val.toFixed(2)}%`} />
              <Bar dataKey="failure_rate" fill="#ef4444" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
};

export default BankPerformance;
