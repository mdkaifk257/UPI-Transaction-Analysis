import os

geo_jsx = """import React, { useState, useEffect } from 'react';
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
"""

behavior_jsx = """import React, { useState, useEffect } from 'react';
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
"""

predictive_jsx = """import React, { useState, useEffect } from 'react';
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
"""

risk_jsx = """import React, { useState, useEffect } from 'react';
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
"""

market_jsx = """import React, { useState, useEffect } from 'react';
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
"""

docs_jsx = """import React from 'react';

const Documentation = () => {
  return (
    <div className="animate-fade-in">
      <div className="header-title">
        <span style={{ fontWeight: '800' }}>Documentation</span> 
        <span style={{ color: 'var(--text-secondary)', fontWeight: '400', fontSize: '18px' }}>/ Tech Stack</span>
      </div>
      <div className="glass-card" style={{ padding: '32px', lineHeight: '1.6' }}>
        <h2 style={{ marginBottom: '16px', color: 'var(--accent-blue)' }}>Architecture & Tech Stack</h2>
        <ul style={{ listStylePosition: 'inside', color: 'var(--text-secondary)', marginBottom: '24px' }}>
          <li><strong>Frontend:</strong> React 18, Vite, React Router DOM</li>
          <li><strong>Styling:</strong> Vanilla CSS with CSS Variables (Dark Theme, Glassmorphism)</li>
          <li><strong>Charts:</strong> Recharts (D3.js based declarative charts)</li>
          <li><strong>Icons:</strong> Lucide React</li>
          <li><strong>Backend:</strong> Python 3, FastAPI, Uvicorn</li>
          <li><strong>Data Processing:</strong> Pandas, NumPy</li>
          <li><strong>Predictive Models:</strong> Statsmodels (SARIMAX)</li>
        </ul>
        
        <h2 style={{ marginBottom: '16px', color: 'var(--accent-purple)' }}>Data Sources</h2>
        <p style={{ color: 'var(--text-secondary)', marginBottom: '12px' }}>
          The primary data source is <code style={{ background: 'rgba(255,255,255,0.1)', padding: '2px 6px', borderRadius: '4px' }}>upi_transactions_dataset.csv</code>.
        </p>
        <p style={{ color: 'var(--text-secondary)' }}>
          To demonstrate enterprise analytics capabilities, geographic distribution, user behavior (time of day), 
          and risk scores are mocked/augmented at runtime in the backend using reproducible probabilistic models.
        </p>
      </div>
    </div>
  );
};
export default Documentation;
"""

files = {
    'GeoAnalysis.jsx': geo_jsx,
    'UserBehavior.jsx': behavior_jsx,
    'PredictiveAnalysis.jsx': predictive_jsx,
    'FraudRisk.jsx': risk_jsx,
    'MarketComparison.jsx': market_jsx,
    'Documentation.jsx': docs_jsx
}

for name, content in files.items():
    with open(f"frontend/src/pages/{name}", 'w', encoding='utf-8') as f:
        f.write(content)

