import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { ScatterChart, Scatter, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell } from 'recharts';

const FraudRisk = () => {
  const [data, setData] = useState([]);
  
  useEffect(() => {
    axios.get('http://127.0.0.1:8000/api/risk').then(res => setData(res.data));
  }, []);

  return (
    <div className="animate-fade-in">
      <div className="header-title">
        <span style={{ fontWeight: '800' }}>Fraud & Risk Analysis</span> 
        <span style={{ color: 'var(--text-secondary)', fontWeight: '400', fontSize: '18px' }}>/ Security</span>
      </div>
      <div className="glass-card" style={{ height: '500px', padding: '24px' }}>
        <h3 style={{ fontSize: '18px', marginBottom: '20px', fontWeight: '600' }}>Transaction Value vs Risk Score</h3>
        <ResponsiveContainer width="100%" height="90%">
          <ScatterChart margin={{ top: 20, right: 20, bottom: 20, left: 20 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
            <XAxis type="number" dataKey="Transaction_Value" name="Value" stroke="var(--text-secondary)" unit="₹" />
            <YAxis type="number" dataKey="Risk_Score" name="Risk Score" stroke="var(--text-secondary)" />
            <Tooltip cursor={{ strokeDasharray: '3 3' }} contentStyle={{ background: 'var(--bg-tertiary)', border: 'none' }} />
            <Scatter name="Transactions" data={data}>
              {data.map((entry, index) => (
                <Cell key={`cell-${index}`} fill={entry.Risk_Score > 70 ? '#ef4444' : (entry.Risk_Score > 40 ? '#f59e0b' : '#10b981')} />
              ))}
            </Scatter>
          </ScatterChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
};
export default FraudRisk;
