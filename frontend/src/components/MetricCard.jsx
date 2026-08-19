import React from 'react';

const MetricCard = ({ title, value, subtext, icon: Icon, color, isHighRisk }) => {
  const bgStyle = {
    background: `rgba(${color || '59, 130, 246'}, 0.15)`,
    color: `rgb(${color || '59, 130, 246'})`,
  };

  return (
    <div className={`glass-card metric-card ${isHighRisk ? 'border-red-500' : ''}`}>
      <div>
        <div className="metric-title">{title}</div>
        <div className="metric-value">{value}</div>
        {subtext && <div className="metric-subtext">{subtext}</div>}
      </div>
      {Icon && (
        <div className="metric-icon-box" style={bgStyle}>
          <Icon size={22} />
        </div>
      )}
    </div>
  );
};

export default MetricCard;
