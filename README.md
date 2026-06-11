# 📊 Superstore Sales Performance Analytics
### Future Interns – Data Science & Analytics | Task 1

<div align="center">

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-11557C?style=for-the-badge)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Status](https://img.shields.io/badge/Status-Complete-10b981?style=for-the-badge)

**Atharv Pravin Patil** | B.Tech Computer Engineering | Future Interns – Data Science & Analytics

</div>

---

## 🎯 Project Overview

This project delivers a **complete business intelligence analysis** of the Superstore USA sales dataset (2014–2017). It transforms 9,994 transaction records into actionable business intelligence through rigorous data analysis, professional visualizations, and a fully interactive executive dashboard.

The analysis answers critical business questions:
- Where is revenue growing — and where is profit bleeding?
- Which products, categories, and regions drive sustainable profitability?
- What is the true cost of the discount strategy?
- What should leadership prioritize in the next fiscal year?

---

## 🗂️ Repository Structure

```
FUTURE_DS_01/
├── 📁 data/
│   └── analysis_data.json          # Pre-processed analytical data
├── 📁 dashboard/
│   └── index.html                  # Interactive 7-page BI dashboard
├── 📁 notebooks/
│   ├── superstore_eda.ipynb        # Complete EDA Jupyter Notebook
│   └── run_analysis.py             # Data extraction script
├── 📁 reports/
│   ├── project_report.md           # Full project report
│   ├── executive_summary.md        # Executive summary (1-pager)
│   ├── data_quality_report.md      # Data quality audit
│   └── submission_package.md       # LinkedIn, Resume, GitHub desc
├── 📁 screenshots/
│   ├── revenue_trend.png
│   ├── category_analysis.png
│   ├── subcategory_analysis.png
│   ├── regional_analysis.png
│   ├── state_analysis.png
│   ├── discount_analysis.png
│   └── segment_analysis.png
├── Sample - Superstore.csv         # Source dataset
└── README.md                       # This file
```

---

## 📦 Dataset Description

| Attribute | Value |
|-----------|-------|
| **Source** | Superstore USA Sales Records |
| **File** | `Sample - Superstore.csv` |
| **Rows** | 9,994 |
| **Columns** | 21 |
| **Period** | January 2014 – December 2017 |
| **Geography** | United States (49 states, 4 regions) |
| **Categories** | Furniture, Office Supplies, Technology |

**Key Fields:**
`Order ID` · `Order Date` · `Ship Date` · `Customer ID` · `Segment` · `Region` · `State` · `Category` · `Sub-Category` · `Product Name` · `Sales` · `Quantity` · `Discount` · `Profit`

---

## 🧪 Methodology

```
Data Discovery → Quality Audit → Cleaning → Feature Engineering
      ↓
EDA (Revenue / Category / Regional / Product / Customer)
      ↓
KPI Calculation → Business Insights → Recommendations
      ↓
Interactive Dashboard + Jupyter Notebook + Full Report
```

**Tools Used:** Python 3.13, Pandas, NumPy, Matplotlib, Seaborn, Chart.js, HTML5/CSS3

---

## 📈 Key KPIs

| KPI | Value |
|-----|-------|
| **Total Revenue** | $2,297,200.86 |
| **Total Profit** | $286,397.02 |
| **Profit Margin** | 12.47% |
| **Total Orders** | 5,009 |
| **Total Customers** | 793 |
| **Unique Products** | 1,862 |
| **Avg Order Value** | $458.61 |
| **Total Units Sold** | 37,873 |
| **YoY Growth (2016→2017)** | +20.36% |

---

## 🖥️ Interactive Dashboard

**File:** [`dashboard/index.html`](dashboard/index.html) — Open directly in any browser. No server required.

| Page | Content |
|------|---------|
| **Page 1 – Executive Overview** | TOP KPIs, sparklines, dual-axis trends, category & segment splits, key highlights |
| **Page 2 – Revenue Analytics** | Monthly/Quarterly revenue & profit trends, QoQ growth rate, seasonal intensity heatmap |
| **Page 3 – Product Intelligence** | Sub-category revenue & margins, discount bands vs profit impact, top/worst product lists |
| **Page 4 – Regional Performance** | Regional sales & margin analysis, state performance map & interactive scorecard table |
| **Page 5 – Customer Insights** | Customer lifetime value metrics, segment revenue & order distributions, cohort summaries |
| **Page 6 – AI Insights** | Automated opportunity detection, severity-coded risk factors, strategic recommendations |
| **Page 7 – Settings** | Dark/Light theme toggle with live preview, DAX measure reference library, project info |

## 📊 Visualizations Gallery

The analytical scripts generate several key visualizations to uncover business trends:

| Visualization | Chart Type |
|---|---|
| **Revenue Trend** | Annual & Monthly sales/profit progression over time |
| **Category Analysis** | Comparison of sales, profits, and margins across main categories |
| **Sub-Category deep-dive** | Revenue and profit margins by product sub-category |
| **Regional Performance** | Regional sales contribution and margin efficiency |
| **State Performance** | Top revenue-generating states vs. bottom loss-making states |
| **Discount Impact** | Profit erosion analysis across different discount bands |
| **Segment Analysis** | Revenue share, profit margin, and average order value by customer segment |

### Visualizations Preview

#### 📈 Revenue & Profit Trends
![Revenue Trend](screenshots/revenue_trend.png)

#### 🗂️ Category Performance
![Category Performance](screenshots/category_analysis.png)

#### 🛠️ Sub-Category Analysis
![Sub-Category Analysis](screenshots/subcategory_analysis.png)

#### 🌎 Regional Performance
![Regional Performance](screenshots/regional_analysis.png)

#### 📍 State-Level Performance
![State Performance](screenshots/state_analysis.png)

#### 🏷️ Discount Impact
![Discount Impact](screenshots/discount_analysis.png)

#### 👥 Customer Segment Analysis
![Customer Segment Analysis](screenshots/segment_analysis.png)

---

## 🔍 Top 5 Business Insights

1. **Revenue grew 51.4%** from $484K (2014) to $733K (2017) — accelerating momentum
2. **Furniture earns only 2.49% margin** on $742K revenue — nearly break-even at scale
3. **Discounts ≥31% lose money** — the 51%+ band loses $76,559 in total profit
4. **Texas loses $25,729** despite being the 3rd highest revenue state
5. **No-discount orders achieve 29.5% margin** — more than double the company average

---

## 💡 Top 5 Recommendations

1. **Cap all discounts at 20%** — estimated profit recovery: $80K–$120K/year
2. **Double down on Technology/Copiers** — 17.4%–37.2% margins vs 12.47% average
3. **Audit Texas and Ohio immediately** — $42K in combined recoverable losses
4. **Build a dedicated Q4 playbook** — Q4 2017 alone = 38% of annual revenue
5. **Discontinue loss-making 3D Printers** — Cubify models lose $12,719 on $19K revenue

---

## 🏁 Conclusion & Business Impact

The analysis reveals that while Superstore USA has strong top-line sales performance (growing 51.4% from 2014 to 2017), it suffers from severe margin leakage due to uncontrolled promotional discounting.

By implementing the three highest-leverage recommendations:
- **Discount Caps**: Limiting promotional discount rates to a maximum of 20% (estimated profit recovery: **$80K–$120K/year**).
- **Product Rationalization**: Retiring structurally unprofitable product models like Cubify 3D Printers (recovering **$12,719/year**).
- **Geographic Pricing Adjustments**: Re-evaluating sales and shipping margins in high-volume, net-loss states like Texas and Ohio (potential recovery: **$42,700/year**).

The business can optimize its operational efficiency, raising its blended net profit margin from **12.47% to a target of 15%–18%**. This will translate into an additional **$60K–$130K in annual profit** on current sales volumes, without requiring any new customer acquisition costs.

---


## 🚀 How to Run

### Interactive Dashboard
```bash
# Simply open in browser:
dashboard/index.html
```

### Jupyter Notebook
```bash
pip install pandas matplotlib seaborn numpy
jupyter notebook notebooks/superstore_eda.ipynb
```

### Data Analysis Script
```bash
python notebooks/run_analysis.py
```

---

## 📁 Reports

| Report | Description |
|--------|-------------|
| [`reports/project_report.md`](reports/project_report.md) | Complete technical project report |
| [`reports/executive_summary.md`](reports/executive_summary.md) | 1-page executive summary |
| [`reports/data_quality_report.md`](reports/data_quality_report.md) | Data audit findings |
| [`reports/submission_package.md`](reports/submission_package.md) | LinkedIn, resume, GitHub content |

---

## 👤 Author

**Atharv Pravin Patil**
B.Tech Computer Engineering
Future Interns – Data Science & Analytics Internship
Task 1: Business Sales Performance Analytics
GitHub Repository: `FUTURE_DS_01`

---

<div align="center">
<i>Built with Python · Pandas · Matplotlib · Chart.js · HTML5</i><br>
<b>Future Interns | Data Science & Analytics | Task 1 | 2024</b>
</div>
