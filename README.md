# UPI Transaction Trend Analysis and Predictive Forecasting System

This project analyzes Unified Payments Interface (UPI) transaction trends using AI-powered analytics. It provides insights into transaction growth, bank performance, success/failure rates, transaction segmentation, anomaly detection, and predictive forecasting to support strategic digital payment decision-making.

## 🚀 Features

*   **Executive Summary Dashboard:** High-level KPIs including Total Transactions, Total Value, Average Transaction Value, Success Rate, and Failure Rate.
*   **Transaction Trend Analysis:** Daily trend line charts and monthly growth comparisons.
*   **Transaction Type Analysis:** P2P (Peer-to-Peer) vs P2M (Peer-to-Merchant) transaction distribution.
*   **Bank Performance Dashboard:** Comparative analysis of major banks (SBI, HDFC, ICICI, Axis, Kotak) including volume and success rates.
*   **Failure Analysis:** Tracking and percentage distribution of failed transactions.
*   **Predictive Forecasting:** Time-series forecasting (using SARIMAX) predicting the next 6 months of transaction growth.
*   **Anomaly Detection:** Statistical detection (Z-score) to identify unusual spikes or drops in daily transaction volume.
*   **AI Business Insights:** Automatically generated professional insights based on the real-time dataset.

## 🛠️ Technology Stack

*   **Python 3**
*   **Streamlit:** For the interactive web application framework.
*   **Pandas & Numpy:** For robust data manipulation and statistical analysis.
*   **Plotly:** For interactive, professional-grade data visualizations.
*   **Statsmodels:** For time-series forecasting.

## 🏃‍♂️ How to Run Locally

1.  **Ensure you have Python 3 installed.**
2.  **Navigate to the project directory.**
3.  **Create and activate a virtual environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows use: venv\Scripts\activate
    ```
4.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
5.  **Run the Streamlit application:**
    ```bash
    streamlit run app.py
    ```
6.  Open your web browser and navigate to `http://localhost:8503` (or the port specified in your terminal).

## 🎨 Design

The dashboard utilizes a professional fintech design featuring a clean blue and white theme configured via Streamlit's custom theming capabilities.
