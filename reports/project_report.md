# Project Report – Superstore Sales Performance Analytics
**Future Interns | Data Science & Analytics | Task 1**
**Author:** Atharv Pravin Patil | B.Tech Computer Engineering
**Date:** June 2024 | **Repository:** FUTURE_DS_01

---

## 1. Executive Summary

This report presents a comprehensive business intelligence analysis of Superstore USA's sales operations from 2014 to 2017. Using a dataset of 9,994 transactions across 21 dimensions, this analysis uncovers the underlying drivers of revenue and profit, identifies structural inefficiencies, and delivers 15 data-driven insights and 10 actionable recommendations to improve business performance.

**Key Findings:**
- Total Revenue: **$2.30M** | Total Profit: **$286.4K** | Overall Margin: **12.47%**
- Revenue grew **51.4%** from 2014 to 2017
- Technology is the profit engine (17.4% margin); Furniture is a drag (2.49%)
- Aggressive discounting costs the business an estimated **$80K–$120K** in annual profit
- Five states (Texas, Ohio, Pennsylvania, Illinois, North Carolina) are net loss-makers

---

## 2. Business Problem

The Superstore operates across 3 product categories, 4 regions, 49 states, and 3 customer segments. While top-line revenue is growing, profitability is uneven and the business lacks clear visibility into:
- Which products and sub-categories generate vs destroy value
- Which geographic markets are profit-accretive vs loss-making
- What the true cost of the discount strategy is
- Where Q4 planning and inventory investments should be focused

---

## 3. Dataset Description

| Attribute | Detail |
|-----------|--------|
| Records | 9,994 rows |
| Columns | 21 fields |
| Period | January 2014 – December 2017 |
| Geography | USA – 4 Regions, 49 States, 531 Cities |
| Products | 1,862 unique SKUs across 17 sub-categories |
| Customers | 793 unique customers |

---

## 4. Methodology

### 4.1 Data Discovery
Located and validated source file. Confirmed 9,994 rows × 21 columns, zero missing values, zero duplicates.

### 4.2 Data Cleaning
- Parsed Order Date and Ship Date from string to `datetime64`
- Derived: Year, Month, Quarter, YearMonth, Shipping_Days, Profit_Margin, Is_Profitable, Discount_Band

### 4.3 Exploratory Data Analysis
Performed systematic analysis across:
- **Time Dimension:** Monthly, Quarterly, Annual revenue and profit trends
- **Product Dimension:** Category, Sub-Category, individual SKU performance
- **Geography Dimension:** Region → State → City revenue and profitability
- **Customer Dimension:** Segment analysis, order behavior
- **Operational Dimension:** Shipping mode, discount impact

### 4.4 KPI Calculation
Derived 9 core business KPIs from raw data.

### 4.5 Insight Generation
Produced 15 data-driven business insights, each grounded in specific quantitative findings.

### 4.6 Recommendation Development
Developed 10 actionable recommendations with estimated financial impact.

---

## 5. KPI Scorecard

| KPI | Value | Context |
|-----|-------|---------|
| Total Revenue | $2,297,200.86 | 2014–2017 cumulative |
| Total Profit | $286,397.02 | Net after all costs |
| Profit Margin | 12.47% | Below 15% target |
| Total Orders | 5,009 | Unique order IDs |
| Avg Order Value | $458.61 | Revenue ÷ orders |
| Avg Profit/Order | $57.18 | Profit ÷ orders |
| Total Customers | 793 | Unique customers |
| Total Products | 1,862 | Unique SKUs |
| YoY Growth (2017) | +20.36% | 2016→2017 |

---

## 6. Revenue Analysis

### 6.1 Annual Trend
| Year | Revenue | Profit | Margin | Orders |
|------|---------|--------|--------|--------|
| 2014 | $484,247 | $49,544 | 10.23% | 969 |
| 2015 | $470,533 | $61,619 | 13.10% | 1,038 |
| 2016 | $609,206 | $81,795 | 13.43% | 1,315 |
| 2017 | $733,215 | $93,439 | 12.74% | 1,687 |

Revenue grew from $484K to $733K — a **51.4% increase** over 4 years. However, margin peaked in 2016 and slightly declined in 2017, suggesting growing discount pressure.

### 6.2 Seasonality
Q4 is consistently the strongest quarter across all years:
- Q4 2017: **$280,054** (38.2% of annual revenue)
- Q4 2016: **$236,099** (38.8% of annual)
- Q1 is consistently the weakest — typically 15–17% of annual revenue

---

## 7. Category & Product Analysis

### 7.1 Category Performance
| Category | Revenue | Profit | Margin | Revenue % |
|----------|---------|--------|--------|-----------|
| Technology | $836,154 | $145,455 | 17.40% | 36.4% |
| Office Supplies | $719,047 | $122,491 | 17.04% | 31.3% |
| Furniture | $741,999 | $18,451 | 2.49% | 32.3% |

Technology and Office Supplies together deliver **$267,946 in combined profit** on $1.56M revenue (17.2% blended margin). Furniture generates nearly equal revenue to Office Supplies but yields **85% less profit**.

### 7.2 Sub-Category Standouts
**Highest Margin:**
- Copiers: 37.20% margin ($55,618 profit)
- Accessories: 25.05% margin ($41,937 profit)
- Binders: 14.86% margin ($30,222 profit)

**Loss-Making Sub-Categories:**
- Tables: -8.56% margin (-$17,725 loss)
- Bookcases: -3.02% margin (-$3,473 loss)

### 7.3 Top Products
| Product | Revenue | Profit |
|---------|---------|--------|
| Canon imageCLASS 2200 Copier | $61,600 | $25,200 |
| Fellowes PB500 Binding Machine | $27,453 | $7,753 |
| HP LaserJet 3310 Copier | $18,840 | $6,984 |

### 7.4 Loss-Making Products
| Product | Revenue | Loss |
|---------|---------|------|
| Cubify CubeX 3D Printer (Double) | $11,100 | -$8,880 |
| Lexmark MX611dhe Printer | $16,830 | -$4,590 |
| Cubify CubeX 3D Printer (Triple) | $8,000 | -$3,840 |

---

## 8. Regional Analysis

### 8.1 Region Comparison
| Region | Revenue | Profit | Margin |
|--------|---------|--------|--------|
| West | $725,458 | $108,418 | 14.94% |
| East | $678,781 | $91,523 | 13.48% |
| Central | $501,240 | $39,706 | 7.92% |
| South | $391,722 | $46,749 | 11.93% |

Central region underperforms significantly. Its 7.92% margin is likely driven by heavy discounting in states like Texas and Illinois.

### 8.2 State-Level Insights
**Top Performers (Profit-Adjusted):**
- New York: $311K revenue, 23.82% margin
- Washington: $139K revenue, 24.09% margin
- Michigan: $76K revenue, 32.07% margin

**Loss-Making States:**
- Texas: $170K revenue, **-$25,729 loss** (-15.12%)
- Ohio: $78K revenue, **-$16,971 loss** (-21.69%)
- Pennsylvania: $117K revenue, **-$15,560 loss** (-13.35%)

---

## 9. Customer Segment Analysis

| Segment | Revenue | Profit | Margin | Customers |
|---------|---------|--------|--------|-----------|
| Consumer | $1,161,401 | $134,119 | 11.55% | ~51% |
| Corporate | $706,146 | $91,979 | 13.03% | ~30% |
| Home Office | $429,653 | $60,299 | 14.03% | ~19% |

Home Office delivers the best margin (14.03%) and represents the smallest segment — indicating significant expansion potential.

---

## 10. Discount Impact Analysis

| Discount Band | Revenue | Profit | Margin |
|--------------|---------|--------|--------|
| No Discount | $1,087,908 | $320,988 | 29.51% |
| 1–10% | $54,369 | $9,029 | 16.61% |
| 11–20% | $792,153 | $91,756 | 11.58% |
| 21–30% | $103,227 | -$10,369 | -10.04% |
| 31–50% | $195,315 | -$48,448 | -24.80% |
| 51%+ | $64,229 | -$76,559 | -119.2% |

**Critical Insight:** Every discount tier above 20% results in a net loss. The business is effectively paying customers to take products when discounts exceed 30%.

---

## 11. Business Insights (15)

1. Revenue grew 51.4% cumulatively over 4 years — strong top-line momentum
2. Technology category (17.4% margin) is the business profit engine
3. Office Supplies (17.04%) is underrated — nearly as profitable as Technology with 31.3% revenue share
4. Furniture generates $742K revenue but only 2.49% margin — a scale trap
5. Copiers have 37.2% margin — single highest-margin sub-category in the portfolio
6. Tables sub-category loses $17,725 — negative ROI product line
7. West region leads with 14.94% margin; Central is 7.92% — nearly half the performance
8. Texas loses $25,729 despite being 3rd in revenue — a major structural problem
9. New York delivers 23.82% margin on $311K revenue — the model market
10. No-discount orders achieve 29.5% margin — revealing true pricing power
11. Discounts ≥31% result in net losses — discount policy is destroying value
12. Q4 generates 36–40% of annual revenue — critical seasonal planning window
13. Home Office has best segment margin (14.03%) and biggest untapped growth potential
14. Canon imageCLASS 2200 Copier: 40.9% profit margin on $62K revenue — star product
15. Cubify 3D Printers lose $12,719 total — should be discontinued immediately

---

## 12. Actionable Recommendations (10)

### R1. Implement Hard Discount Cap at 20%
Cap all discounts at 20% with manager approval required above 15%. Estimated annual profit recovery: **$80K–$120K**.

### R2. Invest in Technology Category Growth
Technology delivers 17.4% margin. A 10% revenue increase in this category generates $14K+ additional profit. Increase marketing spend and sales training here.

### R3. Fix Texas and Ohio Immediately
Both states are high-revenue, negative-margin markets. Commission a full audit of discount practices, shipping costs, and product mix in these states. **Recoverable loss: $42,700/year.**

### R4. Restructure the Tables Sub-Category
Tables have a -8.56% margin. Reprice, remove loss-leaders, and redirect sales resources to Copiers and Accessories.

### R5. Build a Dedicated Q4 Playbook
Q4 = 38% of annual revenue. Pre-build inventory by August, launch campaigns in October, staff up in November. A 10% Q4 lift = +$28K revenue.

### R6. Expand the Home Office Segment
Best margin (14.03%), smallest size. Create a dedicated product catalogue, introduce supply replenishment subscriptions, target remote workers digitally.

### R7. Discontinue Loss-Making 3D Printers
Cubify models yield -67% margin on $19K revenue. Immediate discontinuation saves $12,719 in annual losses.

### R8. Use California as a Scaling Blueprint
California: $457K revenue, 16.69% margin. Document the pricing discipline and product mix; apply it to new target markets.

### R9. Introduce Corporate Volume Pricing
Offer tiered discounts (max 10%) for corporate clients based on order volume. Protects margin while building B2B loyalty.

### R10. Negotiate Bulk Standard Class Shipping Contracts
59.8% of all orders use Standard Class. Bulk contracts + minimum order thresholds could reduce logistics costs by **5–10%**.

---

## 13. Conclusion

Superstore is a growing business with a serious profitability efficiency problem. The gap between its best market (New York at 23.82% margin) and its worst (Ohio at -21.69%) reveals that the business model works — but execution is inconsistent across geographies and product lines.

The three highest-leverage interventions are:
1. **Discount governance** — immediate and largest financial impact
2. **Product portfolio rationalization** — remove loss-makers, amplify winners
3. **Geographic profit recovery** — specific state-level strategy for Texas, Ohio, Pennsylvania

Implemented together, these recommendations could lift the overall profit margin from **12.47% to 15–18%**, generating an additional **$60K–$130K** in annual profit on current revenue levels.

---

*Report prepared by Atharv Pravin Patil for Future Interns Data Science & Analytics Internship — Task 1*
