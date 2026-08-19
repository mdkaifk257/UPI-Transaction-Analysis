import React from 'react';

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
