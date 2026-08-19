import React from 'react';
import { Filter, RotateCcw } from 'lucide-react';

const FilterBar = ({ filters, onFilterChange, onReset }) => {
  const banks = ['SBI', 'HDFC', 'ICICI', 'Axis', 'Kotak', 'PNB'];
  const types = ['P2P', 'P2M'];

  return (
    <div className="glass-card filter-bar">
      <div style={{ display: 'flex', alignItems: 'center', gap: '8px', color: 'var(--accent-blue)', fontWeight: '600', fontSize: '14px' }}>
        <Filter size={18} />
        <span>Filters</span>
      </div>

      <div className="filter-item">
        <label className="filter-label">Start Date</label>
        <input
          type="date"
          className="filter-input"
          value={filters.startDate || ''}
          onChange={(e) => onFilterChange('startDate', e.target.value)}
        />
      </div>

      <div className="filter-item">
        <label className="filter-label">End Date</label>
        <input
          type="date"
          className="filter-input"
          value={filters.endDate || ''}
          onChange={(e) => onFilterChange('endDate', e.target.value)}
        />
      </div>

      <div className="filter-item">
        <label className="filter-label">Bank</label>
        <select
          className="filter-select"
          value={filters.bank || ''}
          onChange={(e) => onFilterChange('bank', e.target.value)}
        >
          <option value="">All Banks</option>
          {banks.map((b) => (
            <option key={b} value={b}>{b}</option>
          ))}
        </select>
      </div>

      <div className="filter-item">
        <label className="filter-label">Transaction Type</label>
        <select
          className="filter-select"
          value={filters.type || ''}
          onChange={(e) => onFilterChange('type', e.target.value)}
        >
          <option value="">All Types</option>
          {types.map((t) => (
            <option key={t} value={t}>{t}</option>
          ))}
        </select>
      </div>

      <button
        onClick={onReset}
        style={{
          display: 'flex',
          alignItems: 'center',
          gap: '6px',
          background: 'rgba(255, 255, 255, 0.05)',
          border: '1px solid var(--card-border)',
          color: 'var(--text-secondary)',
          padding: '8px 14px',
          borderRadius: '8px',
          cursor: 'pointer',
          marginTop: 'auto',
          fontSize: '13px'
        }}
      >
        <RotateCcw size={14} />
        Reset
      </button>
    </div>
  );
};

export default FilterBar;
