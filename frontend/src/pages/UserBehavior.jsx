import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { PieChart, Pie, Cell, Tooltip, ResponsiveContainer, Legend } from 'recharts';

const UserBehavior = () => {
  const [data, setData] = useState({ time: [], type: [] });
  
  useEffect(() => {
    axios.get('http://127.0.0.1:8000/api/behavior').then(res => {
      setData({ time: res.data.time_of_day, type: res.data.type_distribution });
    });
  }, []);

  const COLORS = ['#3b82f6', '#8b5cf6', '#10b981', '#ef4444'];

  return (
    <div className="animate-fade-in">
      <div className="header-title">
        <span style={{ fontWeight: '800' }}>User Behavior Insights</span> 
        <span style={{ color: 'var(--text-secondary)', fontWeight: '400', fontSize: '18px' }}>/ UPI Analytics</span>
      </div>
      <div style={{ display: 'flex', gap: '20px' }}>
        <div className="glass-card" style={{ flex: 1, height: '400px', padding: '24px' }}>
          <h3 style={{ fontSize: '18px', marginBottom: '20px', fontWeight: '600', textAlign: 'center' }}>Time of Day Distribution</h3>
          <ResponsiveContainer width="100%" height="80%">
            <PieChart>
              <Pie data={data.time} dataKey="Transaction_Value" nameKey="Time_of_Day" cx="50%" cy="50%" outerRadius={100} label>
                {data.time.map((entry, index) => <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />)}
              </Pie>
              <Tooltip contentStyle={{ background: 'var(--bg-tertiary)', border: 'none' }} />
              <Legend />
            </PieChart>
          </ResponsiveContainer>
        </div>
        <div className="glass-card" style={{ flex: 1, height: '400px', padding: '24px' }}>
          <h3 style={{ fontSize: '18px', marginBottom: '20px', fontWeight: '600', textAlign: 'center' }}>Transaction Type</h3>
          <ResponsiveContainer width="100%" height="80%">
            <PieChart>
              <Pie data={data.type} dataKey="Transaction_Value" nameKey="Type" cx="50%" cy="50%" innerRadius={60} outerRadius={100}>
                <Cell fill="#3b82f6" />
                <Cell fill="#10b981" />
              </Pie>
              <Tooltip contentStyle={{ background: 'var(--bg-tertiary)', border: 'none' }} />
              <Legend />
            </PieChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
};
export default UserBehavior;
