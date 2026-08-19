import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { Package, RotateCcw, AlertTriangle, DollarSign, Wallet } from 'lucide-react';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import MetricCard from '../components/MetricCard';
import FilterBar from '../components/FilterBar';

const Overview = () => {
  const [metrics, setMetrics] = useState({
    total_orders: 0,
    returned_orders: 0,
    return_rate: 0,
    total_revenue: 0,
    avg_refund: 0,
  });
  const [trendData, setTrendData] = useState([]);
  const [filters, setFilters] = useState({ startDate: '', endDate: '', bank: '', type: '' });
  const [loading, setLoading] = useState(true);

  const fetchOverview = async () => {
    setLoading(true);
    try {
      const params = {};
      if (filters.startDate) params.start_date = filters.startDate;
      if (filters.endDate) params.end_date = filters.endDate;
      if (filters.bank) params.bank = filters.bank;
      if (filters.type) params.type = filters.type;

      const [metricsRes, trendRes] = await Promise.all([
        axios.get('http://127.0.0.1:8000/api/metrics', { params }),
        axios.get('http://127.0.0.1:8000/api/trend', { params }),
      ]);

      setMetrics(metricsRes.data);
      setTrendData(trendRes.data);
    } catch (err) {
      console.error('Error fetching overview data:', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchOverview();
  }, [filters]);

  const handleFilterChange = (key, value) => {
    setFilters((prev) => ({ ...prev, [key]: value }));
  };

  const handleReset = () => {
    setFilters({ startDate: '', endDate: '', bank: '', type: '' });
  };

  const formatCurrency = (val) => {
    if (val >= 10000000) return `₹${(val / 10000000).toFixed(2)} Cr`;
    if (val >= 100000) return `₹${(val / 100000).toFixed(2)} Lakh`;
    return `₹${val.toLocaleString()}`;
  };

  return (
    <div className="animate-fade-in">
      <FilterBar filters={filters} onFilterChange={handleFilterChange} onReset={handleReset} />

      <div className="header-title" style={{ marginTop: '24px' }}>
        <span style={{ fontWeight: '800' }}>Dashboard Overview</span>
        <span style={{ color: 'var(--text-secondary)', fontWeight: '400', fontSize: '18px' }}> / UPI Analytics</span>
      </div>

      <div className="metric-grid">
        <MetricCard
          title="Total Transactions"
          value={loading ? '...' : metrics.total_orders.toLocaleString()}
          icon={Package}
          color="59, 130, 246"
        />
        <MetricCard
          title="Failed Transactions"
          value={loading ? '...' : metrics.returned_orders.toLocaleString()}
          subtext={`Out of ${metrics.total_orders} transactions`}
          icon={RotateCcw}
          color="139, 92, 246"
        />
        <MetricCard
          title="Failure Rate"
          value={loading ? '...' : `${metrics.return_rate}%`}
          icon={AlertTriangle}
          color="239, 68, 68"
          isHighRisk={metrics.return_rate > 10}
        />
        <MetricCard
          title="Total Volume"
          value={loading ? '...' : formatCurrency(metrics.total_revenue)}
          icon={DollarSign}
          color="16, 185, 129"
        />
        <MetricCard
          title="Avg Ticket Size"
          value={loading ? '...' : formatCurrency(metrics.avg_refund)}
          icon={Wallet}
          color="59, 130, 246"
        />
      </div>

      <div className="glass-card" style={{ height: '400px', padding: '24px' }}>
        <h3 style={{ fontSize: '18px', marginBottom: '20px', fontWeight: '600' }}>Transaction Volume Trend</h3>
        <ResponsiveContainer width="100%" height="85%">
          <AreaChart data={trendData}>
            <defs>
              <linearGradient id="colorVal" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#3b82f6" stopOpacity={0.4} />
                <stop offset="95%" stopColor="#3b82f6" stopOpacity={0} />
              </linearGradient>
            </defs>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" vertical={false} />
            <XAxis dataKey="date" stroke="var(--text-secondary)" fontSize={12} />
            <YAxis stroke="var(--text-secondary)" fontSize={12} tickFormatter={(val) => `₹${(val / 100000).toFixed(0)}L`} />
            <Tooltip contentStyle={{ background: 'var(--bg-tertiary)', border: '1px solid var(--card-border)', borderRadius: '8px' }} formatter={(val) => `₹${val.toLocaleString()}`} />
            <Area type="monotone" dataKey="value" stroke="#3b82f6" strokeWidth={3} fillOpacity={1} fill="url(#colorVal)" />
          </AreaChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
};

export default Overview;
