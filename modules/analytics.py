import pandas as pd
import numpy as np
from statsmodels.tsa.statespace.sarimax import SARIMAX
from scipy import stats

def detect_anomalies(df, column='Transaction_Volume', threshold=3.0):
    """
    Detect anomalies in time series data using Z-score.
    Returns the dataframe with an 'Anomaly' boolean column.
    """
    if df.empty or len(df) < 5:
        df['Anomaly'] = False
        return df
        
    daily_data = df.groupby('Date')[column].sum().reset_index()
    z_scores = np.abs(stats.zscore(daily_data[column]))
    daily_data['Anomaly'] = z_scores > threshold
    
    # Merge back
    return daily_data

def forecast_transactions(df, periods=6):
    """
    Forecast future transactions (monthly) using SARIMA.
    """
    # Group by month for forecasting
    monthly_data = df.groupby('YearMonth')['Transaction_Volume'].sum().reset_index()
    monthly_data['Date'] = pd.to_datetime(monthly_data['YearMonth'], format='%Y-%m')
    monthly_data = monthly_data.sort_values('Date').set_index('Date')
    
    if len(monthly_data) < 3:
        # Not enough data to forecast properly
        return None
        
    # Fit SARIMA model (simple parameters for general use)
    try:
        model = SARIMAX(monthly_data['Transaction_Volume'], 
                        order=(1, 1, 1), 
                        seasonal_order=(0, 0, 0, 12))
        results = model.fit(disp=False)
        
        # Forecast
        forecast = results.get_forecast(steps=periods)
        forecast_index = pd.date_range(start=monthly_data.index[-1] + pd.DateOffset(months=1), 
                                       periods=periods, freq='MS')
        
        forecast_df = pd.DataFrame({
            'Forecast': forecast.predicted_mean.values,
            'Lower_CI': forecast.conf_int().iloc[:, 0].values,
            'Upper_CI': forecast.conf_int().iloc[:, 1].values
        }, index=forecast_index)
        
        return monthly_data, forecast_df
    except Exception as e:
        print(f"Forecasting error: {e}")
        return None

def generate_insights(df):
    """
    Generate professional AI-like business insights.
    """
    if df.empty:
        return ["No data available for insights."]
        
    insights = []
    
    # 1. Volume and Value Insights
    total_vol = df['Transaction_Volume'].sum()
    total_val = df['Transaction_Value'].sum()
    insights.append(f"**Overall Performance**: The total transaction volume reached **{total_vol:,.0f}**, corresponding to a total value of **₹{total_val:,.2f}**.")
    
    # 2. Success/Failure Insights
    status_counts = df['Status'].value_counts()
    success_rate = (status_counts.get('Success', 0) / len(df)) * 100
    insights.append(f"**Reliability**: The system maintained a success rate of **{success_rate:.1f}%**. Keeping this metric above 98% is recommended for optimal user trust.")
    
    # 3. Bank Performance
    bank_vol = df.groupby('Bank')['Transaction_Volume'].sum().sort_values(ascending=False)
    if not bank_vol.empty:
        top_bank = bank_vol.index[0]
        top_bank_pct = (bank_vol.iloc[0] / total_vol) * 100
        insights.append(f"**Market Share**: **{top_bank}** is leading the transaction volume, accounting for **{top_bank_pct:.1f}%** of all transactions in the selected period.")
        
    # 4. Transaction Type
    type_val = df.groupby('Type')['Transaction_Value'].sum()
    if 'P2M' in type_val and 'P2P' in type_val:
        if type_val['P2M'] > type_val['P2P']:
            insights.append("**Ecosystem Growth**: Merchant transactions (P2M) are generating higher total value than Peer-to-Peer (P2P), indicating strong adoption in retail and commerce.")
        else:
            insights.append("**Ecosystem Growth**: Peer-to-Peer (P2P) transactions are the primary driver of total value, highlighting strong person-to-person network effects.")
            
    return insights
