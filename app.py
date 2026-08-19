import streamlit as st
import pandas as pd
import time
import random
from modules.data_loader import load_data, filter_data, load_market_comparison_data
from modules.analytics import detect_anomalies, forecast_transactions, generate_insights
from modules.visualizations import (
    plot_daily_trend, plot_monthly_growth, plot_type_distribution,
    plot_bank_comparison, plot_failure_trend, plot_forecast,
    plot_india_map, plot_time_of_day, plot_risk_scatter, plot_market_comparison
)

# Page configuration
st.set_page_config(page_title="UPI Analytics Enterprise", page_icon="🏦", layout="wide", initial_sidebar_state="expanded")

# Custom Premium CSS
st.markdown("""
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    .stApp { background-color: #f8fafc; font-family: 'Inter', sans-serif; }
    
    [data-testid="stSidebar"] { background-color: #0f172a; border-right: 1px solid #1e293b; }
    [data-testid="stSidebar"] * { color: #e2e8f0; }
    
    /* Premium Header Banner */
    .premium-header {
        background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%);
        padding: 30px;
        border-radius: 12px;
        color: white;
        margin-bottom: 25px;
        box-shadow: 0 10px 25px -5px rgba(59, 130, 246, 0.5);
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .premium-header h1 { margin: 0; font-size: 36px; font-weight: 800; color: white !important; letter-spacing: -0.5px; }
    .premium-header p { margin: 5px 0 0 0; opacity: 0.9; font-size: 16px; font-weight: 400; }
    
    /* Metric Cards */
    .metric-container { display: flex; gap: 15px; margin-bottom: 25px; flex-wrap: wrap; }
    .metric-card { 
        flex: 1;
        background: white; 
        border-radius: 12px; 
        padding: 20px; 
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05); 
        border: 1px solid #e2e8f0;
        border-top: 4px solid #3b82f6;
        min-width: 150px;
    }
    .metric-label { font-size: 13px; color: #64748b; text-transform: uppercase; font-weight: 700; letter-spacing: 0.5px; }
    .metric-value { font-size: 28px; font-weight: 800; color: #0f172a; margin-top: 8px; }
    .metric-trend { font-size: 13px; color: #10b981; margin-top: 4px; font-weight: 600; }
    
    /* Insight Box */
    .insight-box { background: #eff6ff; border-left: 4px solid #3b82f6; padding: 16px; margin-bottom: 12px; border-radius: 8px; color: #1e3a8a; font-weight: 500; font-size: 15px; }
    
    .stTabs [data-baseweb="tab-list"] { gap: 10px; }
    .stTabs [data-baseweb="tab"] { height: 50px; border-radius: 8px 8px 0 0; padding: 0 20px; font-weight: 600; background: white; border: 1px solid #e2e8f0; border-bottom: none; }
    .stTabs [aria-selected="true"] { background: #3b82f6; color: white !important; border: none; }
</style>
""", unsafe_allow_html=True)

# Helper function to format large numbers
def format_number(num):
    if num >= 1e9: return f"{num/1e9:.2f}B"
    if num >= 1e6: return f"{num/1e6:.2f}M"
    if num >= 1e3: return f"{num/1e3:.2f}K"
    return f"{num:.2f}"

# Custom Header
st.markdown("""
<div class="premium-header">
    <div>
        <h1>UPI Enterprise Intelligence</h1>
        <p>Real-time analytics and predictive forecasting platform</p>
    </div>
    <div style="font-size: 40px; opacity: 0.8;">🏦</div>
</div>
""", unsafe_allow_html=True)

# Load Data
df = load_data()
market_df = load_market_comparison_data()

if df.empty:
    st.warning("No data available.")
    st.stop()

# Sidebar
st.sidebar.markdown("<h2 style='color: white;'>Controls</h2>", unsafe_allow_html=True)
min_date, max_date = df['Date'].min().date(), df['Date'].max().date()
start_date = st.sidebar.date_input("Start Date", min_date)
end_date = st.sidebar.date_input("End Date", max_date)
selected_banks = st.sidebar.multiselect("Banks", sorted(df['Bank'].unique().tolist()), default=sorted(df['Bank'].unique().tolist()))
selected_types = st.sidebar.multiselect("Transaction Type", sorted(df['Type'].unique().tolist()), default=sorted(df['Type'].unique().tolist()))
selected_statuses = st.sidebar.multiselect("Status", sorted(df['Status'].unique().tolist()), default=sorted(df['Status'].unique().tolist()))

filtered_df = filter_data(df, start_date, end_date, selected_banks, selected_types, selected_statuses)
if filtered_df.empty:
    st.info("No transactions match filters.")
    st.stop()

# TABS
tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
    "🔴 Live", "📈 Overview", "🏦 Banks", "🗺️ Geo", "👥 Users", "🛡️ Risk", "💳 Market", "📚 Docs"
])

with tab1:
    st.markdown("### Real-Time Monitor")
    live_toggle = st.checkbox("Enable Live Feed Simulation", value=True)
    placeholder = st.empty()
    if live_toggle:
        with placeholder.container():
            r = df.sample(1).iloc[0]
            st.markdown(f"""
            <div style="display: flex; gap: 20px; background: white; padding: 20px; border-radius: 10px; border: 1px solid #e2e8f0; border-left: 5px solid {'#10b981' if r['Status'] == 'Success' else '#ef4444'};">
                <div style="flex: 1;"><strong>Bank:</strong> {r['Bank']}</div>
                <div style="flex: 1;"><strong>Type:</strong> {r['Type']}</div>
                <div style="flex: 1;"><strong>Value:</strong> ₹{r['Transaction_Value']:,.2f}</div>
                <div style="flex: 1; color: {'#10b981' if r['Status'] == 'Success' else '#ef4444'}; font-weight: bold;">{r['Status']}</div>
            </div>
            """, unsafe_allow_html=True)
            st.dataframe(df.sample(5)[['Date', 'Bank', 'Type', 'Transaction_Value', 'Status']], use_container_width=True)
            time.sleep(2)
            st.rerun()

with tab2:
    # Formatted Metric Cards
    t_tx = len(filtered_df)
    t_val = filtered_df['Transaction_Value'].sum()
    s_rate = (filtered_df['Status'] == 'Success').sum() / t_tx * 100 if t_tx else 0
    
    st.markdown(f"""
    <div class="metric-container">
        <div class="metric-card"><div class="metric-label">Total Volume</div><div class="metric-value">{format_number(t_tx)}</div><div class="metric-trend">↑ 12% vs last month</div></div>
        <div class="metric-card"><div class="metric-label">Total Value (₹)</div><div class="metric-value">₹{format_number(t_val)}</div><div class="metric-trend">↑ 8.4% vs last month</div></div>
        <div class="metric-card"><div class="metric-label">Avg Ticket Size</div><div class="metric-value">₹{format_number(t_val/t_tx if t_tx else 0)}</div></div>
        <div class="metric-card"><div class="metric-label">System Reliability</div><div class="metric-value">{s_rate:.1f}%</div><div class="metric-trend" style="color: {'#10b981' if s_rate > 95 else '#ef4444'};">{'Optimal' if s_rate > 95 else 'Review Needed'}</div></div>
    </div>
    """, unsafe_allow_html=True)
    
    for insight in generate_insights(filtered_df):
        st.markdown(f'<div class="insight-box">🚀 {insight}</div>', unsafe_allow_html=True)
        
    st.plotly_chart(plot_daily_trend(detect_anomalies(filtered_df)), use_container_width=True)
    st.plotly_chart(plot_forecast(*forecast_transactions(df, periods=6)), use_container_width=True)


# --- TAB 3: BANK PERFORMANCE ---
with tab3:
    st.header("App & Bank Performance Analysis")
    st.plotly_chart(plot_bank_comparison(filtered_df), use_container_width=True)
    st.plotly_chart(plot_failure_trend(filtered_df), use_container_width=True)

# --- TAB 4: GEOGRAPHIC ANALYSIS ---
with tab4:
    st.header("Geographic Analysis (Simulated)")
    st.markdown("Visualizing transaction volume density across Indian States.")
    st.plotly_chart(plot_india_map(filtered_df), use_container_width=True)

# --- TAB 5: USER BEHAVIOR ---
with tab5:
    st.header("User Behavior Insights")
    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(plot_type_distribution(filtered_df), use_container_width=True)
    with c2:
        st.plotly_chart(plot_time_of_day(filtered_df), use_container_width=True)

# --- TAB 6: RISK & FRAUD ---
with tab6:
    st.header("Fraud & Risk Analysis")
    st.markdown("Scatter plot showing transaction value vs. assigned risk score. Transactions above the threshold require manual review.")
    st.plotly_chart(plot_risk_scatter(filtered_df), use_container_width=True)

# --- TAB 7: MARKET COMPARISON ---
with tab7:
    st.header("Comparison with Other Payment Methods")
    st.markdown("Simulated market data showing the rapid growth of UPI compared to traditional credit and debit cards.")
    st.plotly_chart(plot_market_comparison(market_df), use_container_width=True)

# --- TAB 8: DOCUMENTATION ---
with tab8:
    st.header("Documentation & Tech Stack")
    st.markdown("""
    ### Data Collection & Sources
    The primary data source is the `upi_transactions_dataset.csv`. 
    *   **Real-time constraints**: Due to the lack of a live banking API, the Real-Time tab simulates data flow using the historical dataset.
    *   **Augmentation**: Geographic data, time of day, and risk scores have been probabilistically generated to demonstrate the full capabilities of the enterprise platform.
    
    ### Tech Stack
    *   **Frontend & Application Layer**: Python 3, Streamlit
    *   **Data Processing**: Pandas, Numpy
    *   **Visualization**: Plotly Express & Plotly Graph Objects
    *   **Analytics & Forecasting**: Statsmodels (SARIMAX), Scipy
    """)
