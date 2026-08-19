import os

pages = {
    'GeoAnalysis': 'Geographical Analysis',
    'UserBehavior': 'User Behavior Insights',
    'PredictiveAnalysis': 'Predictive Forecast',
    'FraudRisk': 'Fraud & Risk Analysis',
    'MarketComparison': 'Market Comparison',
    'Documentation': 'Tech Stack & Documentation'
}

template = """import React from 'react';

const {component} = () => {{
  return (
    <div className="animate-fade-in">
      <div className="header-title">
        <span style={{{{ fontWeight: '800' }}}}>{title}</span> 
        <span style={{{{ color: 'var(--text-secondary)', fontWeight: '400', fontSize: '18px' }}}}>/ UPI Analytics</span>
      </div>
      <div className="glass-card" style={{{{ height: '400px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}}}>
        <h2 style={{{{ color: 'var(--text-secondary)' }}}}>{title} Component Loading...</h2>
      </div>
    </div>
  );
}};

export default {component};
"""

for component, title in pages.items():
    path = f"frontend/src/pages/{component}.jsx"
    with open(path, 'w') as f:
        f.write(template.format(component=component, title=title))
