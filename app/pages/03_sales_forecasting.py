import os
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# Import custom modules
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
from src.data_loader import load_and_preprocess_data
from src.forecasting import generate_sales_forecast

st.set_page_config(page_title="Sales Forecasting ML", page_icon="🔮", layout="wide")

# Inject styling
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

css_path = os.path.join(os.path.dirname(__file__), "../styles.css")
if os.path.exists(css_path):
    local_css(css_path)

@st.cache_data
def cached_load():
    return load_and_preprocess_data()

df = cached_load()

st.markdown("<h1>Predictive Sales Forecasting 🔮</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #94a3b8; font-size: 1.1rem; margin-top: -15px;'>Utilize Machine Learning and Time Series models to forecast monthly revenue trends.</p>", unsafe_allow_html=True)
st.markdown("---")

# Explanation alert
st.info(
    "💡 **About this Model**: This page runs a **Holt-Winters Exponential Smoothing** algorithm. "
    "It analyzes historical sales data, captures underlying trends and monthly seasonal patterns, "
    "and projects them into the future. Perfect for showing statistical modeling skills in interviews!"
)

# Sidebar Filters
st.sidebar.markdown("### Forecasting Parameters")
categories = sorted(df['Category'].unique().tolist())
selected_category = st.sidebar.selectbox("Select Forecast Category", options=["All"] + categories)
forecast_horizon = st.sidebar.slider("Forecast Horizon (Months)", min_value=3, max_value=24, value=12, step=3)

# Run forecast
try:
    forecast_df, diagnostics = generate_sales_forecast(
        df, 
        category=selected_category, 
        forecast_months=forecast_horizon
    )
    
    # 1. KPIs for Forecast
    hist_only = forecast_df[forecast_df['Type'] == 'Historical']
    fore_only = forecast_df[forecast_df['Type'] == 'Forecast']
    
    total_fore_revenue = fore_only['Sales'].sum()
    avg_fore_monthly = fore_only['Sales'].mean()
    peak_fore_month = fore_only.loc[fore_only['Sales'].idxmax()]
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">🔮 Total Forecasted Sales</div>
            <div class="metric-value">${total_fore_revenue:,.2f}</div>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">📅 Avg Monthly Forecast</div>
            <div class="metric-value-profit">${avg_fore_monthly:,.2f}</div>
        </div>
        """, unsafe_allow_html=True)
        
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">⭐ Peak Forecasted Month</div>
            <div class="metric-value-qty">${peak_fore_month['Sales']:,.2f}</div>
            <div style="font-size: 0.85rem; color: #94a3b8; margin-top: 2px;">({peak_fore_month['Date'].strftime('%b %Y')})</div>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    # 2. Main Visualization: Line Chart of Historical vs Forecasted
    st.markdown(f"### {selected_category} Sales Forecast (Next {forecast_horizon} Months)")
    
    fig = go.Figure()
    
    # Historical Sales
    fig.add_trace(go.Scatter(
        x=hist_only['Date'],
        y=hist_only['Sales'],
        name='Historical Sales',
        mode='lines+markers',
        line=dict(color='#00bbf9', width=3),
        marker=dict(size=5)
    ))
    
    # Forecasted Sales (Connecting historical last point to forecast first point)
    connect_df = pd.concat([hist_only.tail(1), fore_only], ignore_index=True)
    
    fig.add_trace(go.Scatter(
        x=connect_df['Date'],
        y=connect_df['Sales'],
        name='Forecasted Sales',
        mode='lines+markers',
        line=dict(color='#f15bb5', width=3, dash='dash'),
        marker=dict(size=5)
    ))
    
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#f8fafc'),
        margin=dict(l=0, r=0, t=10, b=0),
        xaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', title="Timeline"),
        yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', title="Sales ($)"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # 3. Model Diagnostics & Student Tips
    st.markdown("<br>", unsafe_allow_html=True)
    diag_col, tip_col = st.columns([1, 1])
    
    with diag_col:
        st.markdown("### Model Diagnostics")
        st.markdown("These statistics evaluate model performance. Lower values indicate better fit and information retention.")
        
        diag_data = {
            "Metric": list(diagnostics.keys()),
            "Value": [f"{v:.4f}" if isinstance(v, float) else str(v) for v in diagnostics.values()]
        }
        st.table(pd.DataFrame(diag_data))
        
    with tip_col:
        st.markdown("### Resume & Interview Tips")
        st.markdown(
            "- **How to explain this in interviews**: 'I integrated a time-series forecasting capability "
            "using Python's statsmodels, running Holt-Winters Triple Exponential Smoothing. "
            "This model decomposes sales into Level, Trend, and Seasonality, which handles monthly peaks like Black Friday sales.'\n"
            "- **Future Improvement**: Mention that in a real-world scenario, you could also experiment "
            "with XGBoost or Prophet, incorporating promotional calendars and macroeconomic indicators as external features."
        )

except Exception as e:
    st.error(f"❌ Could not generate forecast: {str(e)}")
