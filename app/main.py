import os
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
import plotly.graph_objects as go

import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.data_loader import load_and_preprocess_data, get_kpi_summary

from src.sql_queries import (
    category_sales,
    region_sales,
    top_products,
    monthly_sales
)


st.set_page_config(
    page_title="Sales Executive Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


def local_css(file_name):
    with open(file_name) as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )


css_path = os.path.join(
    os.path.dirname(__file__),
    "styles.css"
)

if os.path.exists(css_path):
    local_css(css_path)



@st.cache_data
def cached_load():

    try:
        return load_and_preprocess_data()

    except FileNotFoundError:

        st.error(
            "⚠️ Data file not found!"
        )

        st.stop()



df = cached_load()


# SQL DATA

sql_category_df = category_sales()

sql_region_df = region_sales()

sql_product_df = top_products()

sql_monthly_df = monthly_sales()



# HEADER

st.markdown(
    "<h1>Sales Executive Summary 📊</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='color:#94a3b8;font-size:1.1rem;'>Real-time operational dashboard for executive oversight.</p>",
    unsafe_allow_html=True
)

st.markdown("---")



# SIDEBAR

st.sidebar.markdown(
    "### Dashboard Filters"
)


min_date = df['Order Date'].min().to_pydatetime()

max_date = df['Order Date'].max().to_pydatetime()



start_date, end_date = st.sidebar.slider(
    "Select Date Range",
    min_value=min_date,
    max_value=max_date,
    value=(min_date,max_date),
    format="YYYY-MM-DD"
)



regions = sorted(
    df['Region'].unique().tolist()
)

selected_regions = st.sidebar.multiselect(
    "Select Regions",
    regions,
    default=regions
)



categories = sorted(
    df['Category'].unique().tolist()
)


selected_categories = st.sidebar.multiselect(
    "Select Categories",
    categories,
    default=categories
)



filtered_df = df[
    (df['Order Date'] >= pd.to_datetime(start_date)) &
    (df['Order Date'] <= pd.to_datetime(end_date)) &
    (df['Region'].isin(selected_regions)) &
    (df['Category'].isin(selected_categories))
]


if filtered_df.empty:

    st.warning(
        "No data available"
    )

    st.stop()



# KPI

kpis = get_kpi_summary(filtered_df)


col1,col2,col3,col4 = st.columns(4)



with col1:

    st.metric(
        "💰 Total Revenue",
        f"${kpis['Total Sales']:,.2f}"
    )



with col2:

    st.metric(
        "📈 Total Profit",
        f"${kpis['Total Profit']:,.2f}"
    )



with col3:

    st.metric(
        "📦 Items Sold",
        f"{kpis['Total Quantity']:,}"
    )



with col4:

    st.metric(
        "💼 Profit Margin",
        f"{kpis['Profit Margin (%)']:.2f}%"
    )



st.markdown("<br>",unsafe_allow_html=True)



# INSIGHTS

with st.expander(
    "💡 Automated Business Insights",
    expanded=True
):

    from src.insights import generate_insights

    insights = generate_insights(filtered_df)

    for i in insights:

        st.write(i)
# VISUALIZATIONS

row1_col1, row1_col2 = st.columns([2,1])


# MONTHLY SALES TREND (SQL)

with row1_col1:

    st.markdown("### Revenue Trend")

    trend_df = sql_monthly_df.copy()

    trend_df['Month'] = trend_df['Month'].astype(str)


    fig = go.Figure()


    fig.add_trace(
        go.Scatter(
            x=trend_df['Month'],
            y=trend_df['Monthly_Sales'],
            name="Revenue",
            mode="lines+markers",
            line=dict(
                color="#00f5d4",
                width=3
            )
        )
    )


    fig.update_layout(

        paper_bgcolor='rgba(0,0,0,0)',

        plot_bgcolor='rgba(0,0,0,0)',

        font=dict(
            color="#f8fafc"
        )

    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )




# CATEGORY SALES (SQL)

with row1_col2:


    st.markdown(
        "### Share by Category"
    )


    cat_df = sql_category_df


    fig_pie = px.pie(

        cat_df,

        values="Total_Sales",

        names="Category",

        hole=0.5

    )


    st.plotly_chart(

        fig_pie,

        use_container_width=True

    )





# LOWER ROW


row2_col1,row2_col2 = st.columns(2)



# PRODUCTS


with row2_col1:


    st.markdown("### Top Products by Sales")


    product_df = sql_product_df



    fig_product = px.bar(

        product_df,

        y="Product Name",

        x="Sales",

        orientation="h"

    )


    st.plotly_chart(

        fig_product,

        use_container_width=True

    )





# REGION


with row2_col2:


    st.markdown(
        "### Regional Sales Performance"
    )


    region_df = sql_region_df



    fig_region = px.bar(

        region_df,

        x="Region",

        y="Total_Sales"

    )


    st.plotly_chart(

        fig_region,

        use_container_width=True

    )