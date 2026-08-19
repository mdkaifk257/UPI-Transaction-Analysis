import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# Custom professional color palette
COLORS = {
    'primary': '#2563eb', # Blue
    'secondary': '#60a5fa',
    'accent': '#f59e0b', # Amber
    'success': '#10b981', # Emerald
    'danger': '#ef4444', # Red
    'pie_colors': ['#3b82f6', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6', '#6366f1']
}

def apply_saas_style(fig):
    """Applies a clean, modern SaaS aesthetic to any Plotly figure."""
    fig.update_layout(
        font=dict(family="Inter, sans-serif"),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        hoverlabel=dict(bgcolor="white", font_size=13, font_family="Inter"),
        margin=dict(t=50, l=10, r=10, b=10)
    )
    fig.update_xaxes(showgrid=False, zeroline=False, linecolor='#e5e7eb')
    fig.update_yaxes(showgrid=True, gridcolor='#f3f4f6', zeroline=False, linecolor='#e5e7eb')
    return fig

def plot_daily_trend(anomaly_df):
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=anomaly_df['Date'], y=anomaly_df['Transaction_Volume'],
        mode='lines', name='Daily Volume',
        line=dict(color=COLORS['primary'], width=3),
        fill='tozeroy', fillcolor='rgba(37, 99, 235, 0.1)'
    ))
    if 'Anomaly' in anomaly_df.columns:
        anomalies = anomaly_df[anomaly_df['Anomaly']]
        if not anomalies.empty:
            fig.add_trace(go.Scatter(
                x=anomalies['Date'], y=anomalies['Transaction_Volume'],
                mode='markers', name='Anomaly Detected',
                marker=dict(color=COLORS['danger'], size=10, symbol='circle', line=dict(width=2, color='white'))
            ))
            
    fig.update_layout(title=dict(text='Daily Transaction Volume Trend', font=dict(size=18, color='#111827')), 
                      legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
    return apply_saas_style(fig)

def plot_monthly_growth(df):
    monthly_val = df.groupby('YearMonth')['Transaction_Value'].sum().reset_index()
    fig = px.bar(monthly_val, x='YearMonth', y='Transaction_Value',
                 title='Monthly Transaction Value Growth',
                 labels={'YearMonth': '', 'Transaction_Value': 'Value (₹)'},
                 color_discrete_sequence=[COLORS['primary']])
    fig.update_layout(title=dict(font=dict(size=18, color='#111827')))
    return apply_saas_style(fig)

def plot_type_distribution(df):
    type_counts = df['Type'].value_counts().reset_index()
    type_counts.columns = ['Type', 'Count']
    fig = px.pie(type_counts, values='Count', names='Type',
                 title='Transaction Type Distribution',
                 color_discrete_sequence=[COLORS['primary'], COLORS['secondary']], hole=0.6)
    fig.update_traces(textposition='inside', textinfo='percent+label', marker=dict(line=dict(color='#ffffff', width=2)))
    fig.update_layout(title=dict(font=dict(size=18, color='#111827')), showlegend=False)
    return apply_saas_style(fig)

def plot_bank_comparison(df):
    bank_stats = df.groupby('Bank').agg({'Transaction_Volume': 'sum'}).reset_index().sort_values('Transaction_Volume', ascending=True)
    fig = px.bar(bank_stats, x='Transaction_Volume', y='Bank', orientation='h',
                 title='Transaction Volume by Bank',
                 labels={'Transaction_Volume': 'Total Volume', 'Bank': ''},
                 color='Transaction_Volume', color_continuous_scale='Blues')
    fig.update_layout(title=dict(font=dict(size=18, color='#111827')), coloraxis_showscale=False)
    return apply_saas_style(fig)

def plot_failure_trend(df):
    failed_df = df[df['Status'] == 'Failed'].groupby('Date').size().reset_index(name='Failures')
    fig = px.area(failed_df, x='Date', y='Failures', title='Failed Transactions Over Time',
                  color_discrete_sequence=[COLORS['danger']])
    fig.update_traces(fillcolor='rgba(239, 68, 68, 0.2)', line=dict(width=2))
    fig.update_layout(title=dict(font=dict(size=18, color='#111827')))
    return apply_saas_style(fig)

def plot_forecast(historical_df, forecast_df):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=historical_df.index, y=historical_df['Transaction_Volume'],
                             mode='lines+markers', name='Historical Data',
                             line=dict(color=COLORS['primary'], width=3)))
    fig.add_trace(go.Scatter(x=forecast_df.index, y=forecast_df['Forecast'],
                             mode='lines+markers', name='Forecast',
                             line=dict(color=COLORS['accent'], width=3, dash='dash')))
    fig.add_trace(go.Scatter(x=list(forecast_df.index) + list(forecast_df.index)[::-1],
                             y=list(forecast_df['Upper_CI']) + list(forecast_df['Lower_CI'])[::-1],
                             fill='toself', fillcolor='rgba(245, 158, 11, 0.1)',
                             line=dict(color='rgba(255,255,255,0)'), name='Confidence Interval'))
    fig.update_layout(title=dict(text='6-Month Growth Projection', font=dict(size=18, color='#111827')),
                      legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
    return apply_saas_style(fig)

def plot_india_map(df):
    if 'State' not in df.columns: return go.Figure()
    state_vol = df.groupby('State')['Transaction_Volume'].sum().reset_index()
    fig = px.treemap(state_vol, path=['State'], values='Transaction_Volume',
                     title='Geographic Heatmap (Volume by State)',
                     color='Transaction_Volume', color_continuous_scale='Blues')
    fig.update_layout(title=dict(font=dict(size=18, color='#111827')), margin=dict(t=50, l=0, r=0, b=0))
    return apply_saas_style(fig)

def plot_time_of_day(df):
    if 'Time_of_Day' not in df.columns: return go.Figure()
    time_vol = df.groupby('Time_of_Day')['Transaction_Volume'].sum().reset_index()
    # Ensure correct order
    order = ['Morning (6AM-12PM)', 'Afternoon (12PM-5PM)', 'Evening (5PM-10PM)', 'Night (10PM-6AM)']
    time_vol['Time_of_Day'] = pd.Categorical(time_vol['Time_of_Day'], categories=order, ordered=True)
    time_vol = time_vol.sort_values('Time_of_Day')
    
    fig = px.bar(time_vol, x='Time_of_Day', y='Transaction_Volume',
                 title='Volume by Time of Day',
                 labels={'Time_of_Day': '', 'Transaction_Volume': 'Volume'},
                 color='Time_of_Day', color_discrete_sequence=COLORS['pie_colors'])
    fig.update_layout(title=dict(font=dict(size=18, color='#111827')), showlegend=False)
    return apply_saas_style(fig)

def plot_risk_scatter(df):
    if 'Risk_Score' not in df.columns: return go.Figure()
    fig = px.scatter(df, x='Transaction_Value', y='Risk_Score', color='Status',
                     hover_data=['Bank', 'Type'],
                     title='Risk Analysis Dashboard',
                     labels={'Transaction_Value': 'Transaction Value (₹)', 'Risk_Score': 'AI Risk Score'},
                     color_discrete_map={'Success': COLORS['success'], 'Failed': COLORS['danger']})
    fig.add_hline(y=80, line_dash="dot", line_color=COLORS['danger'], annotation_text="Critical Threshold", annotation_position="bottom right")
    fig.update_layout(title=dict(font=dict(size=18, color='#111827')))
    return apply_saas_style(fig)

def plot_market_comparison(market_df):
    fig = px.line(market_df, x='Month', y='Volume_Millions', color='Method',
                  title='Digital Payments Market Share Comparison',
                  line_shape='spline')
    fig.update_traces(line=dict(width=3))
    fig.update_layout(title=dict(font=dict(size=18, color='#111827')), 
                      legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
    return apply_saas_style(fig)
