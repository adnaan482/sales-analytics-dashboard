import os
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Import custom modules
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
from src.data_loader import load_and_preprocess_data

st.set_page_config(page_title="Product Sales Performance", page_icon="📈", layout="wide")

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

st.markdown("<h1>Product Sales Performance 📈</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #94a3b8; font-size: 1.1rem; margin-top: -15px;'>Detailed breakdown of category performance, product relationships, and shipping operations.</p>", unsafe_allow_html=True)
st.markdown("---")

# Filters (Local to this page)
st.sidebar.markdown("### Filter Analysis")
categories = sorted(df['Category'].unique().tolist())
selected_category = st.sidebar.selectbox("Select Core Category", options=["All"] + categories)

regions = sorted(df['Region'].unique().tolist())
selected_region = st.sidebar.selectbox("Select Core Region", options=["All"] + regions)

# Filter logic
filtered_df = df.copy()
if selected_category != "All":
    filtered_df = filtered_df[filtered_df['Category'] == selected_category]
if selected_region != "All":
    filtered_df = filtered_df[filtered_df['Region'] == selected_region]

# Check empty
if filtered_df.empty:
    st.warning("⚠️ No data available for selected filters.")
    st.stop()

# 1. Product Relationship Analysis (Scatter Plot: Sales vs Profit)
st.markdown("### Sales vs. Profit Relationship")
st.markdown("<p style='color: #94a3b8; font-size: 0.95rem; margin-top: -10px;'>Analyze profitability across orders. Larger dots represent higher quantity. Color indicates discount level.</p>", unsafe_allow_html=True)

fig_scatter = px.scatter(
    filtered_df,
    x='Sales',
    y='Profit',
    color='Discount',
    size='Quantity',
    hover_data=['Product Name', 'Sub-Category', 'Order ID'],
    color_continuous_scale='Portland',
    opacity=0.7
)

fig_scatter.update_layout(
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font=dict(color='#f8fafc'),
    xaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', title="Sales ($)"),
    yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', title="Profit ($)"),
    margin=dict(l=0, r=0, t=10, b=0)
)
st.plotly_chart(fig_scatter, use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# 2. Split analysis: Subcategory Breakdown & Shipping Performance
col1, col2 = st.columns(2)

with col1:
    st.markdown("### Profit Margin by Sub-Category")
    sub_margin = filtered_df.groupby('Sub-Category').agg({
        'Sales': 'sum',
        'Profit': 'sum'
    }).reset_index()
    sub_margin['Margin (%)'] = (sub_margin['Profit'] / sub_margin['Sales']) * 100
    sub_margin = sub_margin.sort_values('Margin (%)', ascending=True)
    
    # Custom colored bar based on positive/negative margin
    colors = ['#ff007f' if val < 0 else '#00f5d4' for val in sub_margin['Margin (%)']]
    
    fig_margin = go.Figure(go.Bar(
        x=sub_margin['Margin (%)'],
        y=sub_margin['Sub-Category'],
        orientation='h',
        marker_color=colors,
    ))
    
    fig_margin.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#f8fafc'),
        margin=dict(l=0, r=0, t=10, b=0),
        xaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', title="Profit Margin (%)"),
        yaxis=dict(showgrid=False)
    )
    st.plotly_chart(fig_margin, use_container_width=True)

with col2:
    st.markdown("### Ship Mode Share and Average Processing Delay")
    # Compute shipping delay
    filtered_df['Ship Delay (Days)'] = (filtered_df['Ship Date'] - filtered_df['Order Date']).dt.days
    ship_stats = filtered_df.groupby('Ship Mode').agg({
        'Sales': 'count',
        'Ship Delay (Days)': 'mean'
    }).rename(columns={'Sales': 'Order Count'}).reset_index()
    
    fig_ship = go.Figure()
    
    # Add Bar for count
    fig_ship.add_trace(go.Bar(
        x=ship_stats['Ship Mode'],
        y=ship_stats['Order Count'],
        name='Order Volume',
        marker_color='#00bbf9',
        yaxis='y'
    ))
    
    # Add Line for delay
    fig_ship.add_trace(go.Scatter(
        x=ship_stats['Ship Mode'],
        y=ship_stats['Ship Delay (Days)'],
        name='Avg Delay (Days)',
        line=dict(color='#fee440', width=3),
        yaxis='y2',
        mode='lines+markers'
    ))
    
    fig_ship.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#f8fafc'),
        margin=dict(l=0, r=0, t=10, b=0),
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', title="Order Volume"),
        yaxis2=dict(
            title="Avg Ship Delay (Days)",
            overlaying='y',
            side='right',
            showgrid=False
        ),
        legend=dict(orientation="h", yanchor="bottom", y=1.05, xanchor="center", x=0.5)
    )
    st.plotly_chart(fig_ship, use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# 3. Data Table View
st.markdown("### Top Selling Products Listing")
st.markdown("<p style='color: #94a3b8; font-size: 0.95rem; margin-top: -10px;'>Scrollable grid displaying the top performing products by quantity sold and revenue.</p>", unsafe_allow_html=True)

product_stats = filtered_df.groupby('Product Name').agg({
    'Sales': 'sum',
    'Quantity': 'sum',
    'Profit': 'sum',
    'Discount': 'mean'
}).sort_values('Sales', ascending=False).reset_index()

product_stats['Sales'] = product_stats['Sales'].map('${:,.2f}'.format)
product_stats['Profit'] = product_stats['Profit'].map('${:,.2f}'.format)
product_stats['Discount'] = (product_stats['Discount'] * 100).map('{:.1f}%'.format)
product_stats.columns = ['Product Name', 'Total Revenue', 'Units Sold', 'Total Profit', 'Avg Discount']

st.dataframe(product_stats.head(50), use_container_width=True, height=300)
