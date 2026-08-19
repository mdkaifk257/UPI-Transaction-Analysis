import React from 'react';
import { NavLink } from 'react-router-dom';
import { 
  LayoutDashboard, 
  Building2, 
  MapPin, 
  Users, 
  TrendingUp, 
  ShieldAlert, 
  PieChart, 
  BookOpen 
} from 'lucide-react';

const Sidebar = () => {
  const menuItems = [
    { path: '/', label: 'Overview', icon: LayoutDashboard },
    { path: '/banks', label: 'Bank Performance', icon: Building2 },
    { path: '/geo', label: 'Geo Analysis', icon: MapPin },
    { path: '/behavior', label: 'User Behavior', icon: Users },
    { path: '/predictive', label: 'Predictive Forecast', icon: TrendingUp },
    { path: '/risk', label: 'Fraud & Risk', icon: ShieldAlert },
    { path: '/market', label: 'Market Comparison', icon: PieChart },
    { path: '/docs', label: 'Documentation', icon: BookOpen },
  ];

  return (
    <aside className="sidebar">
      <div className="sidebar-brand">
        <div className="sidebar-brand-icon">UPI</div>
        <div className="sidebar-brand-title">Trend Analytics</div>
      </div>
      <nav className="sidebar-menu">
        {menuItems.map((item) => {
          const Icon = item.icon;
          return (
            <NavLink
              key={item.path}
              to={item.path}
              className={({ isActive }) => `sidebar-link ${isActive ? 'active' : ''}`}
              end={item.path === '/'}
            >
              <Icon size={18} />
              <span>{item.label}</span>
            </NavLink>
          );
        })}
      </nav>
    </aside>
  );
};

export default Sidebar;
