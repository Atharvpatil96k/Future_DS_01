#!/usr/bin/env python3
"""Generate all chart screenshots for the project."""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os, warnings
warnings.filterwarnings('ignore')

# ── Style ────────────────────────────────────────────────────────────
plt.rcParams.update({
    'figure.facecolor': '#0f172a', 'axes.facecolor': '#1e293b',
    'axes.edgecolor': '#334155', 'axes.labelcolor': '#94a3b8',
    'text.color': '#e2e8f0', 'xtick.color': '#64748b', 'ytick.color': '#64748b',
    'grid.color': '#334155', 'grid.linestyle': '--', 'grid.alpha': 0.4,
    'font.family': 'DejaVu Sans', 'font.size': 10,
    'axes.titlesize': 12, 'axes.titleweight': 'bold', 'axes.titlecolor': '#f1f5f9',
    'figure.dpi': 140,
})
P = ['#3b82f6','#8b5cf6','#06b6d4','#10b981','#f59e0b','#f43f5e','#f97316','#a78bfa']
OUT = r'C:\Users\Atharv Patil\Downloads\FUTURE_DS_01\screenshots'
os.makedirs(OUT, exist_ok=True)

# ── Load ─────────────────────────────────────────────────────────────
df = pd.read_csv(r'C:\Users\Atharv Patil\Downloads\FUTURE_DS_01\Sample - Superstore.csv', encoding='latin-1')
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date']  = pd.to_datetime(df['Ship Date'])
df['Year']       = df['Order Date'].dt.year
df['Quarter']    = df['Order Date'].dt.quarter
df['YearMonth']  = df['Order Date'].dt.strftime('%Y-%m')
df['Profit_Margin'] = df['Profit'] / df['Sales'] * 100
df['Discount_Band'] = pd.cut(df['Discount'], bins=[-0.01,0,0.10,0.20,0.30,0.50,1.0],
    labels=['No Disc.','1-10%','11-20%','21-30%','31-50%','51%+'])

def save(name): plt.savefig(f'{OUT}\\{name}.png', dpi=140, bbox_inches='tight', facecolor='#0f172a'); plt.close()

# ── 1. REVENUE TREND ─────────────────────────────────────────────────
yearly  = df.groupby('Year').agg(Sales=('Sales','sum'), Profit=('Profit','sum')).reset_index()
monthly = df.groupby('YearMonth').agg(Sales=('Sales','sum'), Profit=('Profit','sum')).reset_index().sort_values('YearMonth')

fig, ax = plt.subplots(1, 2, figsize=(15,5))
fig.suptitle('Revenue Trend Analysis | Superstore USA 2014–2017', fontsize=13, fontweight='bold', color='#f1f5f9', y=1.02)
x=np.arange(4); w=0.35
ax[0].bar(x-w/2, yearly['Sales']/1000, w, color='#3b82f6', alpha=0.85, label='Revenue', zorder=3)
ax[0].bar(x+w/2, yearly['Profit']/1000, w, color='#10b981', alpha=0.85, label='Profit', zorder=3)
ax[0].set_xticks(x); ax[0].set_xticklabels(yearly['Year'])
ax[0].set_title('Annual Revenue vs Profit ($K)'); ax[0].legend(); ax[0].grid(axis='y',alpha=0.3)
for i,(s,p) in enumerate(zip(yearly['Sales'],yearly['Profit'])):
    ax[0].text(i-w/2, s/1000+4, f'${s/1000:.0f}K', ha='center', fontsize=8, color='#60a5fa')
    ax[0].text(i+w/2, p/1000+1, f'${p/1000:.0f}K', ha='center', fontsize=8, color='#34d399')

mn=range(len(monthly))
ax[1].plot(mn, monthly['Sales']/1000, color='#3b82f6', lw=2, label='Revenue')
ax[1].fill_between(mn, monthly['Sales']/1000, alpha=0.15, color='#3b82f6')
ax[1].plot(mn, monthly['Profit']/1000, color='#10b981', lw=2, label='Profit')
ax[1].fill_between(mn, monthly['Profit']/1000, alpha=0.15, color='#10b981')
ax[1].set_title('Monthly Revenue Trend'); ax[1].legend()
ax[1].set_xticks(range(0,len(monthly),6))
ax[1].set_xticklabels([monthly['YearMonth'].iloc[i] for i in range(0,len(monthly),6)], rotation=45)
ax[1].grid(axis='y', alpha=0.3)
plt.tight_layout(); save('revenue_trend')
print('Saved: revenue_trend.png')

# ── 2. CATEGORY ANALYSIS ─────────────────────────────────────────────
cat = df.groupby('Category').agg(Sales=('Sales','sum'), Profit=('Profit','sum')).reset_index()
cat['Margin'] = cat['Profit']/cat['Sales']*100

fig, ax = plt.subplots(1, 3, figsize=(16,5))
fig.suptitle('Category Performance Analysis', fontsize=13, fontweight='bold', color='#f1f5f9')
ax[0].barh(cat['Category'], cat['Sales']/1000, color=P[:3], zorder=3)
ax[0].set_title('Revenue ($K)'); ax[0].grid(axis='x',alpha=0.3)
for i,v in enumerate(cat['Sales']/1000): ax[0].text(v+2, i, f'${v:.0f}K', va='center', fontsize=9)

ax[1].barh(cat['Category'], cat['Profit']/1000, color=['#10b981','#f59e0b','#3b82f6'], zorder=3)
ax[1].set_title('Profit ($K)'); ax[1].grid(axis='x',alpha=0.3)
for i,v in enumerate(cat['Profit']/1000): ax[1].text(v+0.3, i, f'${v:.1f}K', va='center', fontsize=9)

ax[2].barh(cat['Category'], cat['Margin'], color=['#10b981','#f43f5e','#8b5cf6'], zorder=3)
ax[2].set_title('Profit Margin (%)'); ax[2].grid(axis='x',alpha=0.3)
for i,v in enumerate(cat['Margin']): ax[2].text(v+0.1, i, f'{v:.2f}%', va='center', fontsize=9)
plt.tight_layout(); save('category_analysis')
print('Saved: category_analysis.png')

# ── 3. SUB-CATEGORY ──────────────────────────────────────────────────
sc = df.groupby('Sub-Category').agg(Sales=('Sales','sum'), Profit=('Profit','sum')).reset_index()
sc['Margin'] = sc['Profit']/sc['Sales']*100
sc_s = sc.sort_values('Sales', ascending=True)
sc_m = sc.sort_values('Margin', ascending=True)

fig, ax = plt.subplots(1, 2, figsize=(16,7))
fig.suptitle('Sub-Category Analysis', fontsize=13, fontweight='bold', color='#f1f5f9')
ax[0].barh(sc_s['Sub-Category'], sc_s['Sales']/1000,
           color=['#f43f5e' if p<0 else '#3b82f6' for p in sc_s['Profit']], zorder=3)
ax[0].set_title('Revenue by Sub-Category ($K)'); ax[0].grid(axis='x',alpha=0.3)

ax[1].barh(sc_m['Sub-Category'], sc_m['Margin'],
           color=['#f43f5e' if m<0 else '#10b981' for m in sc_m['Margin']], zorder=3)
ax[1].axvline(x=0, color='#64748b', ls='--', lw=1)
ax[1].set_title('Profit Margin by Sub-Category (%)'); ax[1].grid(axis='x',alpha=0.3)
plt.tight_layout(); save('subcategory_analysis')
print('Saved: subcategory_analysis.png')

# ── 4. REGIONAL ANALYSIS ─────────────────────────────────────────────
reg = df.groupby('Region').agg(Sales=('Sales','sum'), Profit=('Profit','sum')).reset_index()
reg['Margin'] = reg['Profit']/reg['Sales']*100
reg = reg.sort_values('Sales', ascending=False)

fig, ax = plt.subplots(1, 2, figsize=(14,5))
fig.suptitle('Regional Performance Analysis', fontsize=13, fontweight='bold', color='#f1f5f9')
x=np.arange(4); w=0.35
ax[0].bar(x-w/2, reg['Sales']/1000, w, color='#3b82f6', alpha=0.85, label='Revenue', zorder=3)
ax[0].bar(x+w/2, reg['Profit']/1000, w, color='#10b981', alpha=0.85, label='Profit', zorder=3)
ax[0].set_xticks(x); ax[0].set_xticklabels(reg['Region'])
ax[0].set_title('Revenue & Profit by Region ($K)'); ax[0].legend(); ax[0].grid(axis='y',alpha=0.3)

mc = ['#10b981' if m>=12 else '#f59e0b' if m>=8 else '#f43f5e' for m in reg['Margin']]
ax[1].bar(reg['Region'], reg['Margin'], color=mc, zorder=3)
ax[1].axhline(y=reg['Margin'].mean(), color='#94a3b8', ls='--', lw=1, label=f'Avg {reg["Margin"].mean():.1f}%')
ax[1].set_title('Profit Margin by Region (%)'); ax[1].legend(); ax[1].grid(axis='y',alpha=0.3)
for i,(r,m) in enumerate(zip(reg['Region'],reg['Margin'])): ax[1].text(i, m+0.2, f'{m:.2f}%', ha='center', fontsize=9)
plt.tight_layout(); save('regional_analysis')
print('Saved: regional_analysis.png')

# ── 5. STATE ANALYSIS ────────────────────────────────────────────────
st = df.groupby('State').agg(Sales=('Sales','sum'), Profit=('Profit','sum')).reset_index()
st['Margin'] = st['Profit']/st['Sales']*100
top10 = st.nlargest(10,'Sales')
bot5  = st.nsmallest(5,'Profit')

fig, ax = plt.subplots(1, 2, figsize=(16,5))
fig.suptitle('State-Level Performance', fontsize=13, fontweight='bold', color='#f1f5f9')
ax[0].barh(top10['State'], top10['Sales']/1000, color='#3b82f6', alpha=0.85, zorder=3)
ax[0].set_title('Top 10 States by Revenue ($K)'); ax[0].grid(axis='x',alpha=0.3)
for i,v in enumerate(top10['Sales']/1000): ax[0].text(v+1, i, f'${v:.0f}K', va='center', fontsize=8)

ax[1].barh(bot5['State'], bot5['Profit']/1000, color='#f43f5e', alpha=0.85, zorder=3)
ax[1].axvline(x=0, color='#94a3b8', ls='--')
ax[1].set_title('Bottom 5 States by Profit ($K)'); ax[1].grid(axis='x',alpha=0.3)
for i,v in enumerate(bot5['Profit']/1000): ax[1].text(v-0.5, i, f'${v:.1f}K', va='center', ha='right', fontsize=8)
plt.tight_layout(); save('state_analysis')
print('Saved: state_analysis.png')

# ── 6. DISCOUNT IMPACT ───────────────────────────────────────────────
disc = df.groupby('Discount_Band').agg(Sales=('Sales','sum'), Profit=('Profit','sum')).reset_index()
disc['Margin'] = disc['Profit']/disc['Sales']*100

fig, ax = plt.subplots(1, 3, figsize=(17,5))
fig.suptitle('Discount Impact Analysis', fontsize=13, fontweight='bold', color='#f1f5f9')
ax[0].bar(disc['Discount_Band'], disc['Sales']/1000, color='#3b82f6', zorder=3)
ax[0].set_title('Revenue by Discount Band ($K)'); ax[0].tick_params(axis='x',rotation=30); ax[0].grid(axis='y',alpha=0.3)

cp = ['#10b981' if p>=0 else '#f43f5e' for p in disc['Profit']]
ax[1].bar(disc['Discount_Band'], disc['Profit']/1000, color=cp, zorder=3)
ax[1].axhline(y=0, color='#94a3b8', ls='--')
ax[1].set_title('Profit by Discount Band ($K)'); ax[1].tick_params(axis='x',rotation=30); ax[1].grid(axis='y',alpha=0.3)

cm = ['#10b981' if m>=0 else '#f43f5e' for m in disc['Margin']]
ax[2].bar(disc['Discount_Band'], disc['Margin'], color=cm, zorder=3)
ax[2].axhline(y=0, color='#94a3b8', ls='--')
ax[2].set_title('Profit Margin by Discount Band (%)'); ax[2].tick_params(axis='x',rotation=30); ax[2].grid(axis='y',alpha=0.3)
plt.tight_layout(); save('discount_analysis')
print('Saved: discount_analysis.png')

# ── 7. SEGMENT ANALYSIS ──────────────────────────────────────────────
seg = df.groupby('Segment').agg(Sales=('Sales','sum'), Profit=('Profit','sum'), Orders=('Order ID','nunique')).reset_index()
seg['Margin'] = seg['Profit']/seg['Sales']*100
seg['AvgOrd'] = seg['Sales']/seg['Orders']

fig, ax = plt.subplots(1, 3, figsize=(16,5))
fig.suptitle('Customer Segment Analysis', fontsize=13, fontweight='bold', color='#f1f5f9')
ax[0].pie(seg['Sales'], labels=seg['Segment'], autopct='%1.1f%%', colors=P[:3],
          startangle=90, wedgeprops=dict(width=0.45, edgecolor='#0f172a', lw=2),
          textprops={'color':'#e2e8f0','fontsize':10})
ax[0].set_title('Revenue Share')

ax[1].bar(seg['Segment'], seg['Margin'], color=['#10b981' if m>=12 else '#f59e0b' for m in seg['Margin']], zorder=3)
ax[1].set_title('Profit Margin (%)'); ax[1].grid(axis='y',alpha=0.3)
for i,m in enumerate(seg['Margin']): ax[1].text(i, m+0.1, f'{m:.2f}%', ha='center', fontsize=9)

ax[2].bar(seg['Segment'], seg['AvgOrd'], color=P[:3], zorder=3)
ax[2].set_title('Avg Order Value ($)'); ax[2].grid(axis='y',alpha=0.3)
for i,v in enumerate(seg['AvgOrd']): ax[2].text(i, v+2, f'${v:.0f}', ha='center', fontsize=9)
plt.tight_layout(); save('segment_analysis')
print('Saved: segment_analysis.png')

print('\nAll 7 screenshots generated successfully!')
print(f'Location: {OUT}')
