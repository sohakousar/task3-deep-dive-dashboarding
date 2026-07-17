# 📊 Deep-Dive Analysis Report — Customer Segmentation (RFM)
### ApexPlanet Internship | Task 3: Deep-Dive Analysis & Interactive Dashboarding
**Author:** Syeda Soha Kousar | **College:** GPCET, Kurnool | B.Tech CSE
**Offer Letter ID:** APSPL2635870

---

## 1. Objective

Perform a deep-dive **Customer Segmentation Analysis** using RFM (Recency, Frequency, Monetary) scoring to classify all 947 unique customers into five behavioral segments, understand each segment's revenue contribution and purchasing patterns, and propose targeted business strategies for each group.

---

## 2. Methodology — RFM Scoring

| Dimension | Definition | Scoring |
|-----------|-----------|---------|
| **Recency (R)** | Days since the customer's most recent order (lower = better) | 1–3 (3 = most recent) |
| **Frequency (F)** | Number of orders placed by the customer | 1–3 (3 = most frequent) |
| **Monetary (M)** | Total amount spent by the customer | 1–3 (3 = highest spender) |
| **RFM Total** | Sum of R + F + M scores | 3–9 |

**Segmentation Rules Applied:**
- **Champions** (Total ≥ 8) — Bought very recently, spend the most, highest frequency
- **Loyalists** (Total ≥ 6) — Regular customers with good spending
- **Potential** (Total ≥ 5) — Recent buyers who could grow into Loyalists
- **At-Risk** (Total ≥ 4) — Haven't bought recently, declining engagement
- **Lost** (Total < 4) — Lowest recency, frequency, and spend — inactive customers

**Reference Date for Recency Calculation:** 2 January 2026

---

## 3. Segment Results

| Segment | Customers | Revenue | Avg Spend | Avg Recency | Avg Frequency | Revenue Share |
|---------|-----------|---------|-----------|-------------|---------------|---------------|
| **Champions** | 175 (18.5%) | ₹4.55 Crore | ₹2,59,943 | 83 days | 1.25 orders | **32.6%** |
| **Loyalists** | 422 (44.6%) | ₹6.76 Crore | ₹1,60,296 | 168 days | 1.02 orders | **48.5%** |
| **Potential** | 203 (21.4%) | ₹1.84 Crore | ₹90,679 | 209 days | 1.00 orders | **13.2%** |
| **At-Risk** | 106 (11.2%) | ₹66.2 Lakh | ₹62,446 | 271 days | 1.00 orders | **4.7%** |
| **Lost** | 41 (4.3%) | ₹12.4 Lakh | ₹30,182 | 310 days | 1.00 orders | **0.9%** |
| **Total** | **947** | **₹13.94 Crore** | ₹1,47,200 | — | — | 100% |

---

## 4. Segment Deep-Dive

### 🏆 Champions (175 customers, 32.6% of revenue)
Champions are the strongest customers in the dataset. They purchased the most recently (average 83 days ago), have the highest average spend at ₹2,59,943, and are the only segment showing a repeat purchase rate above 1.0 (avg 1.25 orders). Despite making up only 18.5% of the customer base, they generate nearly a third of all revenue. Their preferred categories skew toward Electronics and Furniture — the two highest-ticket categories in the dataset.

**Strategy:** Protect and reward. Introduce a VIP tier with early access to new products, exclusive offers, and priority support. Any loss from this segment has an outsized revenue impact.

### 💚 Loyalists (422 customers, 48.5% of revenue)
Loyalists are the backbone of the business — the largest segment both by customer count and by total revenue contribution. They spend ₹1,60,296 on average and last ordered around 168 days ago. While their frequency is essentially 1.0 (meaning most have placed just one order), their spend levels are solid and their recency is better than At-Risk and Lost customers.

**Strategy:** Convert Loyalists into Champions. A loyalty points program, personalized product recommendations based on their purchase history, and referral incentives would be the most effective levers here.

### 🎯 Potential (203 customers, 13.2% of revenue)
Potential customers are a promising segment — they spent ₹90,679 on average and their recency of 209 days ago suggests there's still a realistic window to re-engage them before they drift toward At-Risk. Most have made only one purchase, which means the business has not yet given them a strong enough reason to come back.

**Strategy:** Targeted upsell campaigns, "We miss you" emails with a personalized product recommendation, and time-limited offers designed to trigger a second purchase.

### ⚠️ At-Risk (106 customers, 4.7% of revenue)
At-Risk customers have not ordered in an average of 271 days, and their spend of ₹62,446 is well below the overall average. They are approaching the point of no return — if they don't re-engage soon, they will slide into the Lost segment. There is roughly ₹66.2 Lakh in recoverable revenue sitting in this segment.

**Strategy:** Re-engagement campaign with a meaningful discount (15–20%), a sense of urgency (limited time offer), and a short feedback survey to understand why they stopped purchasing.

### 📉 Lost (41 customers, 0.9% of revenue)
Lost customers last ordered an average of 310 days ago and have the lowest average spend at ₹30,182. Their RFM scores are the weakest across all three dimensions. While the recoverable revenue here (₹12.4 Lakh) is small, every recovered customer has potential lifetime value beyond the win-back transaction.

**Strategy:** A low-cost win-back campaign — a "We want you back" email with a significant one-time discount, or a survey to understand what prevented repeat purchasing.

---

## 5. Cohort Retention Analysis

Monthly cohort analysis was performed to track what percentage of customers who first purchased in each month returned in subsequent months.

| Cohort | Month 0 | Month 1 | Month 2 | Month 3 | Beyond |
|--------|---------|---------|---------|---------|--------|
| Jan 2025 | 100% | 1.3% | 0.0% | 1.3% | ~2% |
| Feb 2025 | 100% | 0.0% | 1.2% | 0.0% | ~1% |
| Mar 2025 | 100% | 1.1% | 1.1% | 0.0% | ~4.5% |
| Apr–Dec 2025 | 100% | 0–2.6% | 0–1.3% | 0–1.3% | Declining |

**Key Finding:** Retention across all cohorts is extremely low — typically below 3% in any subsequent month. This confirms the KPI finding of a 5.5% overall retention rate and validates that improving customer retention is the single most impactful business priority.

---

## 6. Live Interactive Dashboard

🔗 **[View Live Dashboard](https://sohakousar.github.io/task3-deep-dive-dashboarding/)**

The dashboard was built using HTML, CSS, and Chart.js and deployed via GitHub Pages. It features:
- **Live filters** — by City, Category, Gender, and Customer Segment (all charts and KPI cards update instantly)
- **5 KPI cards** — Total Revenue, Avg Order Value, Unique Customers, Top Category, Champion Revenue Share
- **7 interactive charts** — Monthly Trend, Category Revenue, Segment Donut, City Revenue, Product Revenue, Gender Split, Top Products
- **RFM Segment Profile Table** — with revenue share bars and recommended action for each segment

---

## 7. Key Insights Summary

| # | Insight | Business Impact |
|---|---------|-----------------|
| 1 | Champions (18.5% of customers) generate 32.6% of revenue | Protect this segment — losing them has outsized revenue impact |
| 2 | Loyalists drive 48.5% of revenue but most have only ordered once | Converting Loyalists to repeat buyers is the biggest growth lever |
| 3 | Overall retention rate is only 5.5% | Critical gap — loyalty program is not optional |
| 4 | At-Risk segment = ₹66.2 Lakh recoverable revenue | Re-engagement campaign has clear ROI |
| 5 | Champions' avg recency is only 83 days vs 310 days for Lost | Recency is the strongest predictor of future spend |

---

## 8. Business Recommendations

| Priority | Action | Target Segment | Expected Impact |
|----------|--------|----------------|----------------|
| 🔴 Critical | Launch loyalty program (points + tiers) | All | +10–15% retention |
| 🔴 Critical | Re-engagement email with 20% discount | At-Risk + Lost | Recover ₹78.6 Lakh |
| 🟡 High | VIP early access + exclusive deals | Champions | Retain 32.6% revenue base |
| 🟡 High | Referral program (₹1,000 credit per referral) | Loyalists | Grow customer base |
| 🟢 Medium | Personalised upsell recommendation emails | Potential | Convert to Loyalists |

---

*Task 3 — Deep-Dive Analysis & Interactive Dashboarding | ApexPlanet 60-Day Data Analytics Internship*
