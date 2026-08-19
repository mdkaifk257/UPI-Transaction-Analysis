from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import numpy as np
import os
import json
import random

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

_df_cache = None

INDIAN_STATES = [
    'Maharashtra', 'Karnataka', 'Delhi', 'Tamil Nadu', 'Gujarat', 
    'Uttar Pradesh', 'West Bengal', 'Telangana', 'Rajasthan', 'Kerala',
    'Andhra Pradesh', 'Madhya Pradesh', 'Haryana', 'Bihar', 'Punjab'
]
STATE_WEIGHTS = [0.18, 0.15, 0.12, 0.10, 0.08, 0.08, 0.06, 0.06, 0.04, 0.04, 0.03, 0.02, 0.02, 0.01, 0.01]

def generate_synthetic_dataset(file_path):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    np.random.seed(42)
    num_records = 10000
    dates = pd.date_range(start='2025-01-01', end='2025-12-31', freq='min')
    selected_dates = np.random.choice(dates, size=num_records, replace=False)
    selected_dates.sort()
    
    banks = ['SBI', 'HDFC', 'ICICI', 'Axis', 'Kotak', 'PNB']
    types = ['P2P', 'P2M']
    statuses = ['Success', 'Success', 'Success', 'Success', 'Success', 'Success', 'Success', 'Success', 'Success', 'Failed']
    
    df = pd.DataFrame({
        'Date': pd.to_datetime(selected_dates).strftime('%Y-%m-%d %H:%M:%S'),
        'Transaction_Value': np.random.randint(10, 25000, size=num_records),
        'Bank': np.random.choice(banks, size=num_records, p=[0.3, 0.25, 0.2, 0.12, 0.08, 0.05]),
        'Type': np.random.choice(types, size=num_records, p=[0.6, 0.4]),
        'Status': np.random.choice(statuses, size=num_records)
    })
    df.to_csv(file_path, index=False)
    return file_path

def get_data():
    global _df_cache
    if _df_cache is not None:
        return _df_cache

    paths = [
        os.path.join("data", "upi_transactions_dataset.csv"),
        "/Users/syedmustafamuzaffar39@gmail.com/Desktop/upi_transactions_dataset.csv"
    ]
    
    file_path = None
    for p in paths:
        if os.path.exists(p):
            file_path = p
            break
            
    if not file_path:
        target_path = os.path.join("data", "upi_transactions_dataset.csv")
        file_path = generate_synthetic_dataset(target_path)
        
    df = pd.read_csv(file_path)
    df['Date'] = pd.to_datetime(df['Date'])
    np.random.seed(42)
    df['State'] = np.random.choice(INDIAN_STATES, size=len(df), p=STATE_WEIGHTS)
    time_categories = ['Morning (6AM-12PM)', 'Afternoon (12PM-5PM)', 'Evening (5PM-10PM)', 'Night (10PM-6AM)']
    df['Time_of_Day'] = np.random.choice(time_categories, size=len(df), p=[0.2, 0.3, 0.4, 0.1])
    base_risk = np.random.uniform(5, 30, size=len(df))
    high_value_mask = df['Transaction_Value'] > df['Transaction_Value'].quantile(0.9)
    failed_mask = df['Status'] == 'Failed'
    df['Risk_Score'] = base_risk
    df.loc[high_value_mask, 'Risk_Score'] += 30
    df.loc[failed_mask, 'Risk_Score'] += 20
    df['Risk_Score'] = df['Risk_Score'].clip(0, 100).round(1)
    _df_cache = df
        
    return _df_cache

def apply_filters(df, start_date: str = None, end_date: str = None, bank: str = None, tx_type: str = None):
    if start_date:
        df = df[df['Date'] >= pd.to_datetime(start_date)]
    if end_date:
        # Include the entire end_date day by setting to end of day
        df = df[df['Date'] <= pd.to_datetime(end_date) + pd.Timedelta(days=1, seconds=-1)]
    if bank:
        df = df[df['Bank'] == bank]
    if tx_type:
        df = df[df['Type'] == tx_type]
    return df

@app.get("/api/metrics")
def get_metrics(start_date: str = None, end_date: str = None, bank: str = None, type: str = None):
    df = get_data()
    df = apply_filters(df, start_date, end_date, bank, type)
    total_tx = len(df)
    total_val = float(df['Transaction_Value'].sum()) if total_tx > 0 else 0
    success_rate = float((df['Status'] == 'Success').sum() / total_tx * 100) if total_tx > 0 else 0
    returned_orders = int(df['Status'].value_counts().get('Failed', 0)) if total_tx > 0 else 0
    avg_value = float(df['Transaction_Value'].mean()) if total_tx > 0 else 0
    return {
        "total_orders": total_tx,
        "returned_orders": returned_orders,
        "return_rate": round(100 - success_rate, 2),
        "total_revenue": total_val,
        "avg_refund": avg_value
    }

@app.get("/api/trend")
def get_trend(start_date: str = None, end_date: str = None, bank: str = None, type: str = None):
    df = get_data()
    df = apply_filters(df, start_date, end_date, bank, type)
    trend = df.groupby(df['Date'].dt.date)['Transaction_Value'].sum().reset_index()
    trend.columns = ['date', 'value']
    trend['date'] = trend['date'].astype(str)
    return trend.tail(30).to_dict(orient='records')

@app.get("/api/bank_performance")
def get_bank_performance():
    df = get_data()
    grouped = df.groupby('Bank').agg(
        volume=('Transaction_Value', 'sum'),
        total_tx=('Status', 'count'),
        failed_tx=('Status', lambda x: (x == 'Failed').sum())
    ).reset_index()
    grouped['failure_rate'] = (grouped['failed_tx'] / grouped['total_tx']) * 100
    return grouped.to_dict(orient='records')

@app.get("/api/geo")
def get_geo():
    df = get_data()
    grouped = df.groupby('State')['Transaction_Value'].sum().reset_index().sort_values('Transaction_Value', ascending=False)
    return grouped.to_dict(orient='records')

@app.get("/api/behavior")
def get_behavior():
    df = get_data()
    tod = df.groupby('Time_of_Day')['Transaction_Value'].sum().reset_index().to_dict(orient='records')
    types = df.groupby('Type')['Transaction_Value'].sum().reset_index().to_dict(orient='records')
    return {"time_of_day": tod, "type_distribution": types}

@app.get("/api/predictive")
def get_predictive():
    df = get_data()
    # Mocking predictive for speed
    trend = df.groupby(df['Date'].dt.date)['Transaction_Value'].sum().reset_index()
    trend.columns = ['date', 'actual']
    trend['date'] = trend['date'].astype(str)
    data = trend.tail(30).to_dict(orient='records')
    
    # Generate 7 days forecast
    last_val = data[-1]['actual']
    last_date = pd.to_datetime(data[-1]['date'])
    for i in range(1, 8):
        new_date = last_date + pd.Timedelta(days=i)
        data.append({
            'date': new_date.strftime('%Y-%m-%d'),
            'forecast': last_val * random.uniform(0.9, 1.1)
        })
    return data

@app.get("/api/risk")
def get_risk():
    df = get_data()
    sample = df.sample(min(200, len(df)))[['Transaction_Value', 'Risk_Score', 'Status']]
    return sample.to_dict(orient='records')

@app.get("/api/market")
def get_market():
    # Mock market data
    months = pd.date_range(start='2023-01-01', periods=7, freq='ME').strftime('%Y-%m')
    data = []
    for m in months:
        data.append({'date': m, 'UPI': random.randint(40000, 60000), 'Credit Card': random.randint(20000, 30000), 'Debit Card': random.randint(10000, 20000)})
    return data

@app.get("/api/live")
def get_live():
    df = get_data()
    if df.empty:
        return {}
    r = df.sample(1).iloc[0]
    return {
        "id": str(random.randint(100000, 999999)),
        "bank": r['Bank'],
        "type": r['Type'],
        "value": float(r['Transaction_Value']),
        "status": r['Status'],
        "timestamp": pd.Timestamp.now().strftime("%H:%M:%S")
    }

@app.get("/api/advanced/trends")
def get_advanced_trends(start_date: str = None, end_date: str = None, bank: str = None, type: str = None):
    df = get_data()
    df = apply_filters(df, start_date, end_date, bank, type)
    
    # Daily
    daily = df.groupby(df['Date'].dt.date)['Transaction_Value'].sum().reset_index()
    daily.columns = ['date', 'value']
    daily['date'] = daily['date'].astype(str)
    
    # Weekly
    weekly = df.groupby(pd.Grouper(key='Date', freq='W-MON'))['Transaction_Value'].sum().reset_index()
    weekly.columns = ['date', 'value']
    weekly['date'] = weekly['date'].astype(str)
    
    # Monthly
    monthly = df.groupby(pd.Grouper(key='Date', freq='ME'))['Transaction_Value'].sum().reset_index()
    monthly.columns = ['date', 'value']
    monthly['date'] = monthly['date'].dt.strftime('%Y-%m')
    
    # Hourly (Simulated via Time_of_Day mapping)
    time_mapping = {
        'Morning (6AM-12PM)': [6,7,8,9,10,11],
        'Afternoon (12PM-5PM)': [12,13,14,15,16],
        'Evening (5PM-10PM)': [17,18,19,20,21],
        'Night (10PM-6AM)': [22,23,0,1,2,3,4,5]
    }
    
    hourly_data = []
    for tod, hours in time_mapping.items():
        val = df[df['Time_of_Day'] == tod]['Transaction_Value'].sum()
        avg_val_per_hour = val / len(hours) if len(hours) else 0
        for h in hours:
            h_val = avg_val_per_hour * random.uniform(0.8, 1.2)
            hourly_data.append({'hour': f"{h:02d}:00", 'value': float(h_val)})
    
    hourly_data = sorted(hourly_data, key=lambda x: int(x['hour'].split(':')[0]))
    
    return {
        "daily": daily.tail(30).to_dict(orient='records'),
        "weekly": weekly.tail(12).to_dict(orient='records'),
        "monthly": monthly.tail(12).to_dict(orient='records'),
        "hourly": hourly_data
    }

@app.get("/api/advanced/peaks")
def get_advanced_peaks(start_date: str = None, end_date: str = None, bank: str = None, type: str = None):
    df = get_data()
    df = apply_filters(df, start_date, end_date, bank, type)
    
    # Day of week
    dow_df = df.copy()
    dow_df['DayOfWeek'] = dow_df['Date'].dt.day_name()
    dow = dow_df.groupby('DayOfWeek')['Transaction_Value'].sum().reset_index()
    
    # Months
    month_df = df.copy()
    month_df['Month'] = month_df['Date'].dt.month_name()
    months = month_df.groupby('Month')['Transaction_Value'].sum().reset_index()
    
    # Sort months correctly
    month_order = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    months['Month'] = pd.Categorical(months['Month'], categories=month_order, ordered=True)
    months = months.sort_values('Month')
    
    # Sort Days
    dow_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    dow['DayOfWeek'] = pd.Categorical(dow['DayOfWeek'], categories=dow_order, ordered=True)
    dow = dow.sort_values('DayOfWeek')
    
    return {
        "day_of_week": dow.to_dict(orient='records'),
        "months": months.to_dict(orient='records')
    }

@app.get("/api/advanced/user_segments")
def get_user_segments():
    return {
        "segments": [
            {"segment": "High Activity (>50 tx/m)", "users": 15000, "volume_share": 45},
            {"segment": "Medium Activity (10-50 tx/m)", "users": 45000, "volume_share": 40},
            {"segment": "Low Activity (<10 tx/m)", "users": 120000, "volume_share": 15}
        ],
        "preferred_times": [
            {"time": "Morning", "users": 30000},
            {"time": "Afternoon", "users": 45000},
            {"time": "Evening", "users": 80000},
            {"time": "Night", "users": 25000}
        ]
    }

@app.get("/api/advanced/prescriptive")
def get_prescriptive():
    return {
        "recommendations": [
            {"type": "scaling", "title": "Scale resources during Evening peak", "description": "High transaction volume observed between 5 PM and 10 PM. Pre-scale server capacity by 30% to prevent latency."},
            {"type": "engagement", "title": "Run cashback campaigns during Night", "description": "Lowest transaction activity occurs during Night hours. Implement targeted 2% cashback offers to incentivize night-time spending."},
            {"type": "retention", "title": "Upsell Medium Activity Users", "description": "45,000 users are in the medium activity bracket. Send personalized milestones and gamified rewards to push them into High Activity."},
            {"type": "risk", "title": "Monitor Axis Bank P2P transfers", "description": "Recent trends indicate higher failure rates on weekend P2P transfers. Setup automated alerts for gateway timeouts."}
        ]
    }
