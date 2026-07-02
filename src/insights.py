import pandas as pd

def generate_insights(df):
    """
    Analyzes the sales dataframe and generates dynamic rule-based business insights.
    
    Parameters:
        df (pd.DataFrame): The preprocessed transactions dataframe.
        
    Returns:
        list: A list of string bullet points representing key findings.
    """
    insights = []
    
    if df.empty:
        return ["⚠️ No data available to calculate insights."]
    
    # Ensure dates are parsed
    df = df.copy()
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Ship Date'] = pd.to_datetime(df['Ship Date'])

    # 1. Top Revenue Driver
    cat_sales = df.groupby('Category')['Sales'].sum()
    top_cat = cat_sales.idxmax()
    top_sales = cat_sales.max()
    pct_share = (top_sales / df['Sales'].sum()) * 100
    insights.append(
        f"🏆 **Revenue Leader**: The **{top_cat}** category is the primary revenue driver, "
        f"generating **${top_sales:,.2f}** which accounts for **{pct_share:.1f}%** of total sales."
    )
    
    # 2. Profitability check (Loss Leaders)
    sub_profit = df.groupby('Sub-Category')['Profit'].sum()
    loss_subs = sub_profit[sub_profit < 0]
    if not loss_subs.empty:
        loss_list = ", ".join([f"**{name}** (${value:,.2f})" for name, value in loss_subs.items()])
        insights.append(
            f"⚠️ **Profit Drag**: The following sub-categories are operating at a net loss: {loss_list}. "
            f"Review pricing structures, supplier costs, or discount restrictions for these products."
        )
    else:
        insights.append(
            f"✅ **Healthy Portfolio**: All product sub-categories are currently operating at positive profit margins."
        )
        
    # 3. Discount impact check
    full_price_orders = df[df['Discount'] == 0]
    discounted_orders = df[df['Discount'] > 0]
    
    no_discount_margin = (full_price_orders['Profit'].sum() / full_price_orders['Sales'].sum() * 100) if not full_price_orders.empty else 0
    discount_margin = (discounted_orders['Profit'].sum() / discounted_orders['Sales'].sum() * 100) if not discounted_orders.empty else 0
    
    margin_erosion = no_discount_margin - discount_margin
    if margin_erosion > 5:
        insights.append(
            f"📉 **Margin Erosion**: Discounted orders operate at a **{discount_margin:.1f}%** margin, "
            f"compared to **{no_discount_margin:.1f}%** for full-price items. Discounting erodes your margin by **{margin_erosion:.1f} percentage points**."
        )
    
    # 4. Regional highlights
    reg_sales = df.groupby('Region')['Sales'].sum()
    reg_profit = df.groupby('Region')['Profit'].sum()
    reg_margin = (reg_profit / reg_sales) * 100
    
    top_reg = reg_sales.idxmax()
    lowest_margin_reg = reg_margin.idxmin()
    insights.append(
        f"📍 **Territory Highlights**: The **{top_reg}** region represents your largest market by revenue. "
        f"However, the **{lowest_margin_reg}** region has the lowest profit margin (**{reg_margin.min():.1f}%**)."
    )
    
    # 5. Shipping delay bottlenecks
    df['Ship Delay'] = (df['Ship Date'] - df['Order Date']).dt.days
    avg_delay = df.groupby('Ship Mode')['Ship Delay'].mean()
    slowest_mode = avg_delay.idxmax()
    insights.append(
        f"🚚 **Fulfillment Bottlenecks**: The **{slowest_mode}** ship mode experiences the longest turnaround time, "
        f"averaging **{avg_delay.max():.1f} days** from order placement to shipment."
    )
    
    return insights
