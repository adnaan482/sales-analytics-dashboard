import pandas as pd
import numpy as np
from statsmodels.tsa.holtwinters import ExponentialSmoothing

def generate_sales_forecast(df, category="All", forecast_months=12):
    """
    Aggragates sales data monthly and forecasts future sales using Holt-Winters Exponential Smoothing.
    
    Parameters:
        df (pd.DataFrame): Preprocessed sales data.
        category (str): Product category to filter by (or 'All').
        forecast_months (int): Number of months to forecast ahead.
        
    Returns:
        pd.DataFrame: DataFrame containing historical and forecasted sales.
        dict: Dict containing model performance details.
    """
    # 1. Filter by category if specified
    if category != "All":
        df_filtered = df[df['Category'] == category]
    else:
        df_filtered = df.copy()
        
    # 2. Resample to Monthly Sales
    df_filtered['Order Date'] = pd.to_datetime(df_filtered['Order Date'])
    monthly_sales = df_filtered.set_index('Order Date').resample('MS')['Sales'].sum().reset_index()
    monthly_sales.columns = ['Date', 'Sales']
    
    # 3. Handle small data edge case
    if len(monthly_sales) < 6:
        raise ValueError("Not enough historical data points (minimum 6 months required) to run forecast.")
        
    # Set Date as index for statsmodels
    monthly_sales = monthly_sales.set_index('Date')
    
    # 4. Fit Holt-Winters Exponential Smoothing Model
    # We choose additive trend, and additive seasonality if we have enough data (at least 24 months for annual seasonality)
    # Otherwise, simple additive trend.
    try:
        if len(monthly_sales) >= 24:
            model = ExponentialSmoothing(
                monthly_sales['Sales'], 
                trend='add', 
                seasonal='add', 
                seasonal_periods=12,
                initialization_method="estimated"
            )
        else:
            model = ExponentialSmoothing(
                monthly_sales['Sales'], 
                trend='add', 
                seasonal=None,
                initialization_method="estimated"
            )
        fit_model = model.fit()
    except Exception as e:
        # Fallback to simple double exponential smoothing if estimation fails
        model = ExponentialSmoothing(monthly_sales['Sales'], trend='add', seasonal=None)
        fit_model = model.fit()

    # 5. Forecast Future
    forecast_dates = pd.date_range(
        start=monthly_sales.index[-1] + pd.DateOffset(months=1), 
        periods=forecast_months, 
        freq='MS'
    )
    
    forecast_values = fit_model.forecast(forecast_months)
    # Ensure no negative forecast values (sales cannot be negative)
    forecast_values = np.clip(forecast_values, 0, None)
    
    # Create Forecast DataFrame
    df_forecast = pd.DataFrame({
        'Date': forecast_dates,
        'Sales': forecast_values,
        'Type': 'Forecast'
    })
    
    # Create Historical DataFrame
    df_hist = monthly_sales.reset_index()
    df_hist['Type'] = 'Historical'
    
    # 6. Combine
    df_combined = pd.concat([df_hist, df_forecast], ignore_index=True)
    df_combined['Sales'] = round(df_combined['Sales'], 2)
    
    # 7. Model Details
    model_details = {
        "Akaike Information Criterion (AIC)": fit_model.aic,
        "Bayesian Information Criterion (BIC)": fit_model.bic,
        "Model Name": "Holt-Winters Exponential Smoothing"
    }
    
    return df_combined, model_details
