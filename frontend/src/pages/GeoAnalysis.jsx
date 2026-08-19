import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

const GeoAnalysis = () => {
  const [data, setData] = useState([]);
  
  useEffect(() => {
    axios.get('http://127.0.0.1:8000/api/geo').then(res => setData(res.data));
  }, []);

  return (
    <div className="animate-fade-in">
      <div className="header-title">
        <span style={{ fontWeight: '800' }}>Geographical Analysis</span> 
        <span style={{ color: 'var(--text-secondary)', fontWeight: '400', fontSize: '18px' }}>/ UPI Analytics</span>
      </div>
      <div className="glass-card" style={{ height: '500px', padding: '24px' }}>
        <h3 style={{ fontSize: '18px', marginBottom: '20px', fontWeight: '600' }}>Transaction Volume by State</h3>
        <ResponsiveContainer width="100%" height="90%">
          <BarChart data={data} layout="vertical" margin={{ top: 5, right: 30, left: 60, bottom: 5 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" horizontal={true} vertical={false} />
            <XAxis type="number" stroke="var(--text-secondary)" tickFormatter={(val) => `₹${(val/1000000).toFixed(1)}M`} />
            <YAxis type="category" dataKey="State" stroke="var(--text-secondary)" width={100} fontSize={12} />
            <Tooltip contentStyle={{ background: 'var(--bg-tertiary)', border: '1px solid var(--card-border)' }} formatter={(val) => `₹${val.toLocaleString()}`} />
            <Bar dataKey="Transaction_Value" fill="#8b5cf6" radius={[0, 4, 4, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
};
export default GeoAnalysis;
