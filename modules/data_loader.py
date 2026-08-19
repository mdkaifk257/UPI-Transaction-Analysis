import pandas as pd
import numpy as np
import streamlit as st
import os
import random

INDIAN_STATES = [
    'Maharashtra', 'Karnataka', 'Delhi', 'Tamil Nadu', 'Gujarat', 
    'Uttar Pradesh', 'West Bengal', 'Telangana', 'Rajasthan', 'Kerala',
    'Andhra Pradesh', 'Madhya Pradesh', 'Haryana', 'Bihar', 'Punjab'
]

STATE_WEIGHTS = [0.18, 0.15, 0.12, 0.10, 0.08, 0.08, 0.06, 0.06, 0.04, 0.04, 0.03, 0.02, 0.02, 0.01, 0.01]

@st.cache_data
def load_data():
    """
    Load, preprocess, and augment the UPI transactions dataset.
    """
    file_path = os.path.join("data", "upi_transactions_dataset.csv")
    
    if not os.path.exists(file_path):
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        np.random.seed(42)
        num_records = 10000
        dates = pd.date_range(start='2025-01-01', end='2025-12-31', freq='min')
        selected_dates = np.random.choice(dates, size=num_records, replace=False)
        selected_dates.sort()
        banks = ['SBI', 'HDFC', 'ICICI', 'Axis', 'Kotak', 'PNB']
        types = ['P2P', 'P2M']
        statuses = ['Success', 'Success', 'Success', 'Success', 'Success', 'Success', 'Success', 'Success', 'Success', 'Failed']
        df_gen = pd.DataFrame({
            'Date': pd.to_datetime(selected_dates).strftime('%Y-%m-%d %H:%M:%S'),
            'Transaction_Value': np.random.randint(10, 25000, size=num_records),
            'Bank': np.random.choice(banks, size=num_records, p=[0.3, 0.25, 0.2, 0.12, 0.08, 0.05]),
            'Type': np.random.choice(types, size=num_records, p=[0.6, 0.4]),
            'Status': np.random.choice(statuses, size=num_records)
        })
        df_gen.to_csv(file_path, index=False)
        
    df = pd.read_csv(file_path)
    
    # Convert 'Date' to datetime
    df['Date'] = pd.to_datetime(df['Date'])
    
    # Extract useful time components
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month
    df['Month_Name'] = df['Date'].dt.month_name()
    df['Day'] = df['Date'].dt.day
    df['YearMonth'] = df['Date'].dt.to_period('M').astype(str)
    
    # --- DATA AUGMENTATION (Mocking missing features) ---
    np.random.seed(42) # For reproducibility
    
    # Mock Geographic Data
    df['State'] = np.random.choice(INDIAN_STATES, size=len(df), p=STATE_WEIGHTS)
    
    # Mock Time of Day Behavior
    # Assuming volume happens roughly: 30% Afternoon, 40% Evening, 20% Morning, 10% Night
    time_categories = ['Morning (6AM-12PM)', 'Afternoon (12PM-5PM)', 'Evening (5PM-10PM)', 'Night (10PM-6AM)']
    df['Time_of_Day'] = np.random.choice(time_categories, size=len(df), p=[0.2, 0.3, 0.4, 0.1])
    
    # Calculate an estimated Risk Score (0-100) based on Value and Status
    # Failed high-value transactions get a higher risk score
    base_risk = np.random.uniform(5, 30, size=len(df))
    high_value_mask = df['Transaction_Value'] > df['Transaction_Value'].quantile(0.9)
    failed_mask = df['Status'] == 'Failed'
    
    df['Risk_Score'] = base_risk
    df.loc[high_value_mask, 'Risk_Score'] += 30
    df.loc[failed_mask, 'Risk_Score'] += 20
    df['Risk_Score'] = df['Risk_Score'].clip(0, 100).round(1)
    
    return df

@st.cache_data
def load_market_comparison_data():
    """Generates mock market comparison data for Credit/Debit vs UPI."""
    months = pd.date_range(start='2023-01-01', end='2023-07-01', freq='ME').strftime('%Y-%m')
    data = []
    
    upi_base = 50000
    cc_base = 25000
    dc_base = 15000
    neft_base = 10000
    
    for m in months:
        data.append({'Month': m, 'Method': 'UPI', 'Volume_Millions': upi_base * np.random.uniform(0.9, 1.2)})
        data.append({'Month': m, 'Method': 'Credit Card', 'Volume_Millions': cc_base * np.random.uniform(0.95, 1.05)})
        data.append({'Month': m, 'Method': 'Debit Card', 'Volume_Millions': dc_base * np.random.uniform(0.85, 0.95)})
        data.append({'Month': m, 'Method': 'NEFT/RTGS', 'Volume_Millions': neft_base * np.random.uniform(0.9, 1.1)})
        
        # Simulate growth
        upi_base *= 1.08
        cc_base *= 1.02
        dc_base *= 0.98
        neft_base *= 1.01
        
    return pd.DataFrame(data)

def filter_data(df, start_date, end_date, banks, tx_types, statuses, states=None):
    """Filter dataframe based on user selections."""
    filtered_df = df.copy()
    
    if start_date and end_date:
        filtered_df = filtered_df[(filtered_df['Date'].dt.date >= start_date) & 
                                  (filtered_df['Date'].dt.date <= end_date)]
    if banks:
        filtered_df = filtered_df[filtered_df['Bank'].isin(banks)]
    if tx_types:
        filtered_df = filtered_df[filtered_df['Type'].isin(tx_types)]
    if statuses:
        filtered_df = filtered_df[filtered_df['Status'].isin(statuses)]
    if states and 'State' in filtered_df.columns:
        filtered_df = filtered_df[filtered_df['State'].isin(states)]
        
    return filtered_df
