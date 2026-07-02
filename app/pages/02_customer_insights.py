import os
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Import custom modules
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
from src.data_loader import load_and_preprocess_data

st.set_page_config(page_title="Customer Insights", page_icon="👥", layout="wide")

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

st.markdown("<h1>Customer Segment Insights 👥</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #94a3b8; font-size: 1.1rem; margin-top: -15px;'>Explore distribution patterns of customer purchasing behavior, regional distribution, and top buyers.</p>", unsafe_allow_html=True)
st.markdown("---")

# 1. State Map Visualization (Choropleth map of the US)
st.markdown("### Geography: Revenue Distribution by US State")
state_df = df.groupby('State')['Sales'].sum().reset_index()

# Map of state names to abbreviations for US maps
state_codes = {
    "Alabama": "AL", "Alaska": "AK", "Arizona": "AZ", "Arkansas": "AR", "California": "CA",
    "Colorado": "CO", "Connecticut": "CT", "Delaware": "DE", "Florida": "FL", "Georgia": "GA",
    "Hawaii": "HI", "Idaho": "ID", "Illinois": "IL", "Indiana": "IN", "Iowa": "IA",
    "Kansas": "KS", "Kentucky": "KY", "Louisiana": "LA", "Maine": "ME", "Maryland": "MD",
    "Massachusetts": "MA", "Michigan": "MI", "Minnesota": "MN", "Mississippi": "MS", "Missouri": "MO",
    "Montana": "MT", "Nebraska": "NE", "Nevada": "NV", "New Hampshire": "NH", "New Jersey": "NJ",
    "New Mexico": "NM", "New York": "NY", "North Carolina": "NC", "North Dakota": "ND", "Ohio": "OH",
    "Oklahoma": "OK", "Oregon": "OR", "Pennsylvania": "PA", "Rhode Island": "RI", "South Carolina": "SC",
    "South Dakota": "SD", "Tennessee": "TN", "Texas": "TX", "Utah": "UT", "Vermont": "VT",
    "Virginia": "VA", "Washington": "WA", "West Virginia": "WV", "Wisconsin": "WI", "Wyoming": "WY"
}

state_df['State Code'] = state_df['State'].map(state_codes)

fig_map = px.choropleth(
    state_df,
    locations='State Code',
    locationmode="USA-states",
    color='Sales',
    scope="usa",
    color_continuous_scale="Viridis",
    labels={'Sales': 'Sales ($)'}
)

fig_map.update_layout(
    geo=dict(
        bgcolor='rgba(0,0,0,0)',
        lakecolor='rgba(0, 0, 0, 0)',
        landcolor='rgba(51, 65, 85, 0.2)',
        subunitcolor='rgba(255, 255, 255, 0.15)',
        countrycolor='rgba(255, 255, 255, 0.15)',
        showlakes=True,
    ),
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font=dict(color='#f8fafc'),
    margin=dict(l=0, r=0, t=10, b=0),
)

st.plotly_chart(fig_map, use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# 2. Side-by-side: Top Customers & Segment Analysis
col1, col2 = st.columns(2)

with col1:
    st.markdown("### Top 10 Customers by Total Purchases")
    top_cust = df.groupby(['Customer Name', 'Segment'])['Sales'].sum().sort_values(ascending=False).head(10).reset_index()
    
    fig_cust = px.bar(
        top_cust,
        x='Sales',
        y='Customer Name',
        color='Segment',
        orientation='h',
        color_discrete_map={"Consumer": "#00f5d4", "Corporate": "#00bbf9", "Home Office": "#9b5de5"}
    )
    
    fig_cust.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#f8fafc'),
        margin=dict(l=0, r=0, t=10, b=0),
        xaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', title="Total Spent ($)"),
        yaxis=dict(showgrid=False, title=""),
        legend=dict(orientation="h", yanchor="bottom", y=1.05, xanchor="center", x=0.5)
    )
    # Reverse y-axis to show highest customer at top
    fig_cust.update_yaxes(autorange="reversed")
    st.plotly_chart(fig_cust, use_container_width=True)

with col2:
    st.markdown("### Average Order Value & Margins by Segment")
    segment_stats = df.groupby('Segment').agg({
        'Order ID': 'nunique',
        'Sales': 'sum',
        'Profit': 'sum'
    }).reset_index()
    
    segment_stats['Avg Order Value'] = segment_stats['Sales'] / segment_stats['Order ID']
    segment_stats['Profit Margin (%)'] = (segment_stats['Profit'] / segment_stats['Sales']) * 100
    
    fig_seg = go.Figure()
    
    # Avg Order Value Bar
    fig_seg.add_trace(go.Bar(
        x=segment_stats['Segment'],
        y=segment_stats['Avg Order Value'],
        name='Avg Order Value ($)',
        marker_color='#f15bb5',
        yaxis='y'
    ))
    
    # Margin Line
    fig_seg.add_trace(go.Scatter(
        x=segment_stats['Segment'],
        y=segment_stats['Profit Margin (%)'],
        name='Profit Margin (%)',
        line=dict(color='#fee440', width=3),
        yaxis='y2',
        mode='lines+markers'
    ))
    
    fig_seg.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#f8fafc'),
        margin=dict(l=0, r=0, t=10, b=0),
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', title="Avg Order Value ($)"),
        yaxis2=dict(
            title="Profit Margin (%)",
            overlaying='y',
            side='right',
            showgrid=False
        ),
        legend=dict(orientation="h", yanchor="bottom", y=1.05, xanchor="center", x=0.5)
    )
    st.plotly_chart(fig_seg, use_container_width=True)
