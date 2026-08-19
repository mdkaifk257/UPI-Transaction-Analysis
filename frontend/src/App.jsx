import React from 'react';
import { Routes, Route } from 'react-router-dom';
import Sidebar from './components/Sidebar';
import Overview from './pages/Overview';
import BankPerformance from './pages/BankPerformance';
import GeoAnalysis from './pages/GeoAnalysis';
import UserBehavior from './pages/UserBehavior';
import PredictiveAnalysis from './pages/PredictiveAnalysis';
import FraudRisk from './pages/FraudRisk';
import MarketComparison from './pages/MarketComparison';
import Documentation from './pages/Documentation';

function App() {
  return (
    <div className="app-container">
      <Sidebar />
      <main className="main-content">
        <Routes>
          <Route path="/" element={<Overview />} />
          <Route path="/banks" element={<BankPerformance />} />
          <Route path="/geo" element={<GeoAnalysis />} />
          <Route path="/behavior" element={<UserBehavior />} />
          <Route path="/predictive" element={<PredictiveAnalysis />} />
          <Route path="/risk" element={<FraudRisk />} />
          <Route path="/market" element={<MarketComparison />} />
          <Route path="/docs" element={<Documentation />} />
        </Routes>
      </main>
    </div>
  );
}

export default App;
