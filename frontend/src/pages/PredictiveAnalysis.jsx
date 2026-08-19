import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { ComposedChart, Line, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend } from 'recharts';

const PredictiveAnalysis = () => {
  const [data, setData] = useState([]);
  
  useEffect(() => {
    axios.get('http://127.0.0.1:8000/api/predictive').then(res => setData(res.data));
  }, []);

  return (
    <div className="animate-fade-in">
      <div className="header-title">
        <span style={{ fontWeight: '800' }}>Predictive Forecast</span> 
        <span style={{ color: 'var(--text-secondary)', fontWeight: '400', fontSize: '18px' }}>/ AI Models</span>
      </div>
      <div className="glass-card" style={{ height: '500px', padding: '24px' }}>
        <h3 style={{ fontSize: '18px', marginBottom: '20px', fontWeight: '600' }}>SARIMAX 7-Day Forecast</h3>
        <ResponsiveContainer width="100%" height="90%">
          <ComposedChart data={data} margin={{ top: 20, right: 30, left: 20, bottom: 5 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
            <XAxis dataKey="date" stroke="var(--text-secondary)" />
            <YAxis stroke="var(--text-secondary)" tickFormatter={(val) => `₹${val/1000}k`} />
            <Tooltip contentStyle={{ background: 'var(--bg-tertiary)', border: '1px solid var(--card-border)' }} />
            <Legend />
            <Bar dataKey="actual" name="Historical Actuals" fill="#3b82f6" opacity={0.7} />
            <Line type="monotone" dataKey="forecast" name="AI Forecast" stroke="#10b981" strokeWidth={3} strokeDasharray="5 5" dot={true} />
          </ComposedChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
};
export default PredictiveAnalysis;
