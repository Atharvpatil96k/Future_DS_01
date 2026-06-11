#!/usr/bin/env python3
"""
Future Interns Task 1 - Superstore Sales Analysis
Author: Atharv Pravin Patil
"""

import pandas as pd
import numpy as np
import json
import os
import warnings
warnings.filterwarnings('ignore')

# ─── Load Data ───────────────────────────────────────────────────────────────
df = pd.read_csv(r'C:\Users\Atharv Patil\Downloads\FUTURE_DS_01\Sample - Superstore.csv', encoding='latin-1')

# ─── Basic Info ──────────────────────────────────────────────────────────────
print("=" * 60)
print("STEP 1: FILE DISCOVERY & DATASET PROFILE")
print("=" * 60)
print(f"Rows: {len(df)}")
print(f"Columns: {len(df.columns)}")
print(f"Columns: {list(df.columns)}")
print(f"Memory: {df.memory_usage(deep=True).sum() / 1024:.1f} KB")

# ─── Data Quality Audit ───────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("STEP 3: DATA QUALITY AUDIT")
print("=" * 60)
print(f"\nMissing Values:\n{df.isnull().sum()}")
print(f"\nDuplicate Rows: {df.duplicated().sum()}")
print(f"\nData Types:\n{df.dtypes}")
print(f"\nSales Stats:\n{df['Sales'].describe()}")
print(f"\nProfit Stats:\n{df['Profit'].describe()}")

# ─── Data Cleaning ────────────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("STEP 4: DATA CLEANING")
print("=" * 60)

df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month
df['Quarter'] = df['Order Date'].dt.quarter
df['Month_Year'] = df['Order Date'].dt.to_period('M')
df['YearMonth'] = df['Order Date'].dt.strftime('%Y-%m')
df['Shipping_Days'] = (df['Ship Date'] - df['Order Date']).dt.days
print("Cleaned: Parsed dates, added Year/Month/Quarter/Shipping_Days columns")
print(f"Year range: {df['Year'].min()} - {df['Year'].max()}")

# ─── EDA ──────────────────────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("STEP 5: EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# Revenue by Year
yearly = df.groupby('Year').agg(Sales=('Sales','sum'), Profit=('Profit','sum'), Orders=('Order ID','nunique')).reset_index()
print("\nYearly Revenue:")
print(yearly.to_string(index=False))

# Revenue by Quarter
quarterly = df.groupby(['Year','Quarter']).agg(Sales=('Sales','sum'), Profit=('Profit','sum')).reset_index()
print("\nQuarterly Revenue (last 8):")
print(quarterly.tail(8).to_string(index=False))

# Monthly Sales
monthly = df.groupby('YearMonth').agg(Sales=('Sales','sum'), Profit=('Profit','sum')).reset_index()
monthly = monthly.sort_values('YearMonth')

# Category Analysis
cat = df.groupby('Category').agg(
    Sales=('Sales','sum'), Profit=('Profit','sum'), Orders=('Order ID','nunique'), Qty=('Quantity','sum')
).reset_index()
cat['Profit_Margin'] = (cat['Profit'] / cat['Sales'] * 100).round(2)
cat['Sales_Pct'] = (cat['Sales'] / cat['Sales'].sum() * 100).round(2)
print("\nCategory Analysis:")
print(cat.to_string(index=False))

# Sub-Category
subcat = df.groupby('Sub-Category').agg(Sales=('Sales','sum'), Profit=('Profit','sum')).reset_index()
subcat['Margin'] = (subcat['Profit']/subcat['Sales']*100).round(2)
subcat = subcat.sort_values('Sales', ascending=False)
print("\nTop Sub-Categories by Sales:")
print(subcat.head(10).to_string(index=False))

# Region
region = df.groupby('Region').agg(Sales=('Sales','sum'), Profit=('Profit','sum'), Orders=('Order ID','nunique')).reset_index()
region['Margin'] = (region['Profit']/region['Sales']*100).round(2)
region = region.sort_values('Sales', ascending=False)
print("\nRegion Analysis:")
print(region.to_string(index=False))

# State
state = df.groupby('State').agg(Sales=('Sales','sum'), Profit=('Profit','sum')).reset_index()
state['Margin'] = (state['Profit']/state['Sales']*100).round(2)
state_top = state.sort_values('Sales', ascending=False).head(10)
state_bot = state.sort_values('Profit').head(5)
print("\nTop 10 States by Sales:")
print(state_top.to_string(index=False))
print("\nBottom 5 States by Profit:")
print(state_bot.to_string(index=False))

# Segment
seg = df.groupby('Segment').agg(Sales=('Sales','sum'), Profit=('Profit','sum'), Orders=('Order ID','nunique')).reset_index()
seg['Margin'] = (seg['Profit']/seg['Sales']*100).round(2)
print("\nSegment Analysis:")
print(seg.to_string(index=False))

# Top Products
top_products = df.groupby('Product Name').agg(Sales=('Sales','sum'), Profit=('Profit','sum')).reset_index()
top_products_by_sales = top_products.sort_values('Sales', ascending=False).head(10)
top_products_by_profit = top_products.sort_values('Profit', ascending=False).head(10)
worst_products = top_products.sort_values('Profit').head(10)
print("\nTop 10 Products by Sales:")
print(top_products_by_sales[['Product Name','Sales','Profit']].to_string(index=False))
print("\nTop 10 Products by Profit:")
print(top_products_by_profit[['Product Name','Sales','Profit']].to_string(index=False))
print("\nTop 10 Loss-Making Products:")
print(worst_products[['Product Name','Sales','Profit']].to_string(index=False))

# Ship Mode
ship = df.groupby('Ship Mode').agg(Orders=('Order ID','nunique'), Sales=('Sales','sum')).reset_index()
print("\nShip Mode Analysis:")
print(ship.to_string(index=False))

# Discount Impact
df['Discount_Band'] = pd.cut(df['Discount'], bins=[-0.01, 0, 0.1, 0.2, 0.3, 0.5, 1.0],
                              labels=['No Discount','1-10%','11-20%','21-30%','31-50%','51%+'])
disc = df.groupby('Discount_Band').agg(Sales=('Sales','sum'), Profit=('Profit','sum'), Orders=('Order ID','nunique')).reset_index()
print("\nDiscount Impact:")
print(disc.to_string(index=False))

# ─── KPIs ────────────────────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("STEP 6: KPI CALCULATIONS")
print("=" * 60)

total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
total_orders = df['Order ID'].nunique()
total_customers = df['Customer ID'].nunique()
total_products = df['Product ID'].nunique()
profit_margin = (total_profit / total_sales * 100)
avg_order_value = total_sales / total_orders
avg_profit_per_order = total_profit / total_orders
total_qty = df['Quantity'].sum()

# YoY Growth
sales_2017 = df[df['Year']==2017]['Sales'].sum()
sales_2016 = df[df['Year']==2016]['Sales'].sum()
sales_2015 = df[df['Year']==2015]['Sales'].sum()
sales_2018 = df[df['Year']==2018]['Sales'].sum()
yoy_17_18 = (sales_2018 - sales_2017) / sales_2017 * 100 if sales_2017 > 0 else 0
yoy_16_17 = (sales_2017 - sales_2016) / sales_2016 * 100 if sales_2016 > 0 else 0

kpis = {
    "total_sales": round(total_sales, 2),
    "total_profit": round(total_profit, 2),
    "profit_margin": round(profit_margin, 2),
    "total_orders": int(total_orders),
    "total_customers": int(total_customers),
    "total_products": int(total_products),
    "avg_order_value": round(avg_order_value, 2),
    "avg_profit_per_order": round(avg_profit_per_order, 2),
    "total_qty": int(total_qty),
    "yoy_growth_17_18": round(yoy_17_18, 2),
    "yoy_growth_16_17": round(yoy_16_17, 2),
    "sales_2015": round(sales_2015, 2),
    "sales_2016": round(sales_2016, 2),
    "sales_2017": round(sales_2017, 2),
    "sales_2018": round(sales_2018, 2),
}

print(f"Total Revenue:         ${total_sales:,.2f}")
print(f"Total Profit:          ${total_profit:,.2f}")
print(f"Profit Margin:         {profit_margin:.2f}%")
print(f"Total Orders:          {total_orders:,}")
print(f"Total Customers:       {total_customers:,}")
print(f"Total Products:        {total_products:,}")
print(f"Avg Order Value:       ${avg_order_value:,.2f}")
print(f"Avg Profit/Order:      ${avg_profit_per_order:,.2f}")
print(f"Total Qty Sold:        {total_qty:,}")
print(f"YoY Growth 2016-2017:  {yoy_16_17:.2f}%")
print(f"YoY Growth 2017-2018:  {yoy_17_18:.2f}%")

# ─── Build JSON Data for Dashboard ───────────────────────────────────────────
data_out = {
    "kpis": kpis,
    "yearly": yearly.to_dict(orient='records'),
    "monthly": monthly.tail(36).to_dict(orient='records'),
    "category": cat.to_dict(orient='records'),
    "subcat": subcat.to_dict(orient='records'),
    "region": region.to_dict(orient='records'),
    "segment": seg.to_dict(orient='records'),
    "state_top": state_top.to_dict(orient='records'),
    "state_worst": state_bot.to_dict(orient='records'),
    "top_products_sales": top_products_by_sales.head(10).to_dict(orient='records'),
    "top_products_profit": top_products_by_profit.head(10).to_dict(orient='records'),
    "worst_products": worst_products.head(10).to_dict(orient='records'),
    "ship": ship.to_dict(orient='records'),
    "discount": disc.to_dict(orient='records'),
    "quarterly": quarterly.to_dict(orient='records'),
}

os.makedirs(r'C:\Users\Atharv Patil\Downloads\FUTURE_DS_01\data', exist_ok=True)
with open(r'C:\Users\Atharv Patil\Downloads\FUTURE_DS_01\data\analysis_data.json', 'w') as f:
    json.dump(data_out, f, indent=2, default=str)

print("\n✅ Data JSON saved to data/analysis_data.json")
print("✅ Analysis complete!")
