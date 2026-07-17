# 📊 Task 3 — Deep-Dive Analysis & Interactive Dashboarding
### ApexPlanet Software Pvt. Ltd. | 60-Day Data Analytics Internship

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Chart.js](https://img.shields.io/badge/Chart.js-Interactive-orange)
![RFM](https://img.shields.io/badge/Analysis-RFM%20Segmentation-purple)
![Status](https://img.shields.io/badge/Task-Completed-brightgreen)
![Timeline](https://img.shields.io/badge/Timeline-12%20Days-orange)

---

## 🎯 Objective
Answer complex business problems by performing a deep-dive **Customer Segmentation Analysis** using RFM scoring, defining 5 core KPIs, and building a fully interactive dashboard hosted on GitHub Pages.

---

## 🔗 Live Interactive Dashboard
### 👉 [View Dashboard](https://sohakousar.github.io/task3-deep-dive-dashboarding/)
*(Hosted on GitHub Pages — fully interactive with live filters)*

---

## 📁 Repository Structure

```
task3-deep-dive-dashboarding/
│
├── ApexPlanet_DataAnalytics_Dataset.xlsx  ← Original raw dataset
├── cleaned_sales_data.csv                 ← Cleaned dataset (from Task 1)
├── deep_dive_analysis.py                  ← RFM segmentation + chart generation
├── rfm_segments.csv                       ← Output: all customers with RFM scores
├── kpi_definitions.md                     ← 5 KPIs with formulas & rationale
├── deep_dive_report.md                    ← Full written deep-dive report
├── segmentation_analysis.png              ← 5-panel segmentation chart
├── kpi_monitoring.png                     ← KPI monitoring dashboard chart
├── interactive_dashboard.html             ← Live interactive dashboard (GitHub Pages)
└── README.md                              ← This file
```

---

## 📌 Core KPIs Defined

| KPI | Formula | Current Value | Target |
|-----|---------|---------------|--------|
| Average Order Value | Revenue / Orders | ₹1,39,399 | ₹1,60,000 |
| Customer Retention Rate | Repeat / Total × 100 | 5.5% | 20% |
| Champion Revenue Share | Champion Rev / Total | 32.6% | Grow base |
| Electronics Dominance | Electronics / Total | 36.4% | 30–40% |
| High-Value Order Rate | HV Orders / Total × 100 | 25.0% | 30% |

---

## 🔍 Deep-Dive: Customer Segmentation (RFM Analysis)

### What is RFM?
RFM stands for **Recency** (how recently a customer purchased), **Frequency** (how often), and **Monetary** (how much they spent). Each dimension is scored 1–3, and the total score (3–9) determines the customer's segment.

### Segments Identified

| Segment | Customers | Revenue | Avg Spend | Strategy |
|---------|-----------|---------|-----------|----------|
| 🏆 Champions | 175 (18.5%) | ₹4.55 Cr (32.6%) | ₹2,59,943 | VIP rewards + early access |
| 💚 Loyalists | 422 (44.6%) | ₹6.76 Cr (48.5%) | ₹1,60,296 | Loyalty points + referral |
| 🎯 Potential | 203 (21.4%) | ₹1.84 Cr (13.2%) | ₹90,679 | Targeted upsell |
| ⚠️ At-Risk | 106 (11.2%) | ₹66.2 L (4.7%) | ₹62,446 | Re-engagement + discount |
| 📉 Lost | 41 (4.3%) | ₹12.4 L (0.9%) | ₹30,182 | Win-back campaign |

---

## 📊 Interactive Dashboard Features

- ✅ **Live Filters** — City, Category, Gender, Customer Segment
- ✅ **5 KPI Cards** — update dynamically on every filter change
- ✅ **7 Dynamic Charts** — Monthly Trend, Category Revenue, Segment Donut, City Revenue, Product Revenue, Gender Split, Top Products
- ✅ **RFM Segment Table** — revenue share bars + recommended action per segment
- ✅ **GitHub Pages hosted** — no installation needed, opens in any browser

---

## 🚀 How to Run Locally

```bash
git clone https://github.com/sohakousar/task3-deep-dive-dashboarding.git
cd task3-deep-dive-dashboarding

pip install pandas numpy matplotlib seaborn scipy

python deep_dive_analysis.py
# Generates: segmentation_analysis.png, kpi_monitoring.png, rfm_segments.csv
```

**To view the dashboard:** Simply open `interactive_dashboard.html` in any browser — no server needed.

**GitHub Pages deployment:**
1. Go to repo Settings → Pages
2. Source → main branch → / (root) → Save
3. Dashboard live at: `https://sohakousar.github.io/task3-deep-dive-dashboarding/interactive_dashboard.html`

---

## 📽️ LinkedIn Video

🎬 [Watch the 5–7 min Task 3 demo on LinkedIn](https://www.linkedin.com/posts/syeda-soha-kousar_dataanalytics-python-pandas-ugcPost-7483935286029156353-VHaV/?utm_source=social_share_send&utm_medium=member_desktop_web&rcm=ACoAAFjVlAYBBNcxYVsU37kjFQS7d4m59xK_BvM)


---

## 🔗 Related Repos

- 📂 [Task 1 — Data Wrangling](https://github.com/sohakousar/task1-data-wrangling)
- 📂 [Task 2 — EDA & Business Intelligence](https://github.com/sohakousar/task2-eda-business-intelligence)

---

## 👩‍💻 Author

**Syeda Soha Kousar**
B.Tech CSE | G.Pullaiah College of Engineering and Technology, Kurnool (GPCET)
Data Analytics Intern @ ApexPlanet Software Pvt. Ltd.
Offer Letter ID: APSPL2635870

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?logo=linkedin)](https://www.linkedin.com/in/syeda-soha-kousar/)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black?logo=github)](https://github.com/sohakousar/)

---
*Part of the ApexPlanet 60-Day Data Analytics Internship Program*
