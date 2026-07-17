"""
=============================================================
 ApexPlanet Internship - Task 3: Deep-Dive Analysis
 Author  : Syeda Soha Kousar
 College : GPCET, Kurnool | B.Tech CSE
 Analysis: Customer Segmentation (RFM Analysis)
 Dataset : cleaned_sales_data.csv (1000 rows)
=============================================================
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")

# ── Style ─────────────────────────────────────────────────
plt.rcParams.update({
    "figure.facecolor": "#0f0f1a", "axes.facecolor": "#1a1a2e",
    "axes.edgecolor":   "#444466", "axes.labelcolor": "#e0e0ff",
    "xtick.color":      "#aaaacc", "ytick.color":     "#aaaacc",
    "text.color":       "#e0e0ff", "grid.color":      "#2a2a4a",
    "grid.linestyle":   "--",      "grid.alpha":      0.5,
})
SEG_COLORS = {
    "Champions": "#7c6af7", "Loyalists": "#00d4aa",
    "Potential":  "#ffd166", "At-Risk":   "#ff6b9d", "Lost": "#ef476f"
}
PAL = list(SEG_COLORS.values())

# ─────────────────────────────────────────────
# LOAD DATA
# ─────────────────────────────────────────────
df = pd.read_csv("cleaned_sales_data.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
SNAPSHOT = pd.Timestamp("2026-01-02")
print(f"Loaded: {df.shape[0]} rows | {df['customer_id'].nunique()} unique customers\n")


# =============================================================
# STEP 1 — RFM CALCULATION
# =============================================================
print("=" * 60)
print("STEP 1: RFM Analysis")
print("=" * 60)

rfm = df.groupby("customer_id").agg(
    Recency     = ("order_date",   lambda x: (SNAPSHOT - x.max()).days),
    Frequency   = ("order_id",     "count"),
    Monetary    = ("total_sales",  "sum"),
    Customer_Name = ("customer_name", "first"),
    City        = ("city",         "first"),
    Age         = ("age",          "first"),
    Gender      = ("gender",       "first"),
    Top_Product = ("product",      lambda x: x.mode()[0]),
    Top_Category= ("category",     lambda x: x.mode()[0]),
).reset_index()

# Score 1–3
rfm["R_Score"] = pd.cut(rfm["Recency"],   bins=3, labels=[3,2,1]).astype(int)
rfm["F_Score"] = pd.cut(rfm["Frequency"].rank(method="first"), bins=3, labels=[1,2,3]).astype(int)
rfm["M_Score"] = pd.cut(rfm["Monetary"].rank(method="first"),  bins=3, labels=[1,2,3]).astype(int)
rfm["RFM_Total"] = rfm["R_Score"] + rfm["F_Score"] + rfm["M_Score"]

print(f"\nRFM Score Distribution:")
print(rfm["RFM_Total"].value_counts().sort_index().to_string())


# =============================================================
# STEP 2 — SEGMENTATION
# =============================================================
print("\n" + "=" * 60)
print("STEP 2: Customer Segmentation")
print("=" * 60)

def segment(row):
    s = row["RFM_Total"]
    if s >= 8:   return "Champions"
    elif s >= 6: return "Loyalists"
    elif s >= 5: return "Potential"
    elif s >= 4: return "At-Risk"
    else:        return "Lost"

rfm["Segment"] = rfm.apply(segment, axis=1)

seg_summary = rfm.groupby("Segment").agg(
    Customers     = ("customer_id", "count"),
    Total_Revenue = ("Monetary",    "sum"),
    Avg_Spend     = ("Monetary",    "mean"),
    Avg_Recency   = ("Recency",     "mean"),
    Avg_Frequency = ("Frequency",   "mean"),
).round(2)
seg_summary["Revenue_Share_%"] = (seg_summary["Total_Revenue"] / seg_summary["Total_Revenue"].sum() * 100).round(1)

print("\nSegment Summary:")
print(seg_summary.to_string())

rfm.to_csv("rfm_segments.csv", index=False)
print("\nSaved: rfm_segments.csv")


# =============================================================
# STEP 3 — COHORT RETENTION ANALYSIS
# =============================================================
print("\n" + "=" * 60)
print("STEP 3: Monthly Cohort Retention")
print("=" * 60)

df["cohort_month"] = df.groupby("customer_id")["order_date"].transform("min").dt.to_period("M")
df["order_period"]  = df["order_date"].dt.to_period("M")
df["cohort_index"]  = (df["order_period"] - df["cohort_month"]).apply(lambda x: x.n)

cohort_data  = df.groupby(["cohort_month", "cohort_index"])["customer_id"].nunique().reset_index()
cohort_pivot = cohort_data.pivot(index="cohort_month", columns="cohort_index", values="customer_id").fillna(0)
cohort_size  = cohort_pivot.iloc[:, 0]
cohort_pct   = (cohort_pivot.divide(cohort_size, axis=0) * 100).round(1)

print("\nCohort Retention (%):")
print(cohort_pct.to_string())


# =============================================================
# STEP 4 — CHARTS
# =============================================================
print("\n" + "=" * 60)
print("STEP 4: Generating Charts")
print("=" * 60)

# ── CHART 1: Segmentation Deep-Dive (5-panel)
fig = plt.figure(figsize=(18, 13))
fig.patch.set_facecolor("#0f0f1a")
fig.suptitle("Customer Segmentation Deep-Dive (RFM Analysis)", fontsize=20,
             color="#7c6af7", fontweight="bold", y=0.98)
gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.45, wspace=0.35)

# Panel 1: Segment Count (donut)
ax1 = fig.add_subplot(gs[0, 0])
seg_counts = rfm["Segment"].value_counts()
colors_seg = [SEG_COLORS[s] for s in seg_counts.index]
# pyrefly: ignore [bad-unpacking]
wedges, texts, autotexts = ax1.pie(
    seg_counts.values, labels=seg_counts.index, autopct="%1.0f%%",
    colors=colors_seg, startangle=90, wedgeprops=dict(width=0.55), pctdistance=0.78)
for t in texts + autotexts:
    t.set_color("#e0e0ff"); t.set_fontsize(8)
ax1.set_title("Customers by Segment", color="#e0e0ff", fontsize=11)

# Panel 2: Revenue per Segment (bar)
ax2 = fig.add_subplot(gs[0, 1])
seg_rev = rfm.groupby("Segment")["Monetary"].sum().sort_values(ascending=False)
colors2 = [SEG_COLORS[s] for s in seg_rev.index]
bars = ax2.bar(seg_rev.index, seg_rev.values / 1e7, color=colors2, edgecolor="#0f0f1a", width=0.55)
ax2.set_title("Revenue by Segment (₹ Crore)", color="#e0e0ff", fontsize=11)
ax2.set_xlabel("Segment"); ax2.set_ylabel("Revenue (₹ Crore)")
ax2.tick_params(axis="x", rotation=25)
ax2.grid(True, axis="y")
for bar, val in zip(bars, seg_rev.values):
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
             f"₹{val/1e7:.1f}Cr", ha="center", fontsize=8, color="#ffd166")

# Panel 3: Avg Spend per Segment
ax3 = fig.add_subplot(gs[0, 2])
seg_avg = rfm.groupby("Segment")["Monetary"].mean().sort_values(ascending=False)
colors3 = [SEG_COLORS[s] for s in seg_avg.index]
bars3 = ax3.barh(seg_avg.index, seg_avg.values / 1e5, color=colors3, edgecolor="#0f0f1a")
ax3.set_title("Avg Spend per Customer (₹ Lakh)", color="#e0e0ff", fontsize=11)
ax3.set_xlabel("Avg Monetary (₹ Lakh)")
ax3.grid(True, axis="x")
for bar, val in zip(bars3, seg_avg.values):
    ax3.text(bar.get_width() + 0.02, bar.get_y() + bar.get_height()/2,
             f"₹{val/1e5:.1f}L", va="center", fontsize=9, color="#ffd166")

# Panel 4: Recency vs Monetary scatter
ax4 = fig.add_subplot(gs[1, 0:2])
for seg, grp in rfm.groupby("Segment"):
    ax4.scatter(grp["Recency"], grp["Monetary"] / 1e5,
                label=seg, color=SEG_COLORS[seg], s=40, alpha=0.7,
                edgecolors="#0f0f1a", linewidth=0.4)
ax4.set_title("Recency vs Monetary Value (₹ Lakh) by Segment", color="#e0e0ff", fontsize=11)
ax4.set_xlabel("Recency (Days since last order)")
ax4.set_ylabel("Total Spend (₹ Lakh)")
ax4.legend(fontsize=8)
ax4.grid(True)

# Panel 5: Segment × Top Category heatmap
ax5 = fig.add_subplot(gs[1, 2])
seg_cat = df.merge(rfm[["customer_id", "Segment"]], on="customer_id")
hm_data = seg_cat.groupby(["Segment", "category"])["total_sales"].sum().unstack(fill_value=0)
hm_data = hm_data / 1e7
sns.heatmap(hm_data, annot=True, fmt=".1f", cmap="YlOrRd", ax=ax5,
            linewidths=0.5, linecolor="#0f0f1a", annot_kws={"size": 8},
            cbar_kws={"label": "₹ Crore", "shrink": 0.8})
ax5.set_title("Segment × Category Revenue (₹ Cr)", color="#e0e0ff", fontsize=11)
ax5.tick_params(colors="#e0e0ff", rotation=30)

plt.savefig("segmentation_analysis.png", dpi=150, bbox_inches="tight", facecolor="#0f0f1a")
plt.close()
print("Saved: segmentation_analysis.png")


# ── CHART 2: KPI Dashboard Visual
fig2, axes2 = plt.subplots(2, 3, figsize=(18, 10))
fig2.patch.set_facecolor("#0f0f1a")
fig2.suptitle("Core KPI Monitoring Dashboard", fontsize=18,
              color="#7c6af7", fontweight="bold")

# KPI 1: AOV gauge
ax = axes2[0, 0]
current_aov = df["total_sales"].mean()
target_aov  = 160000
pct = min(current_aov / target_aov, 1.0)
theta = np.linspace(np.pi, 0, 100)
ax.plot(np.cos(theta), np.sin(theta), color="#2a2a4a", linewidth=15, solid_capstyle="round")
theta_fill = np.linspace(np.pi, np.pi - np.pi * pct, 100)
ax.plot(np.cos(theta_fill), np.sin(theta_fill), color="#7c6af7", linewidth=15, solid_capstyle="round")
ax.text(0, 0.15, f"₹{current_aov/1000:.0f}K", ha="center", fontsize=16, fontweight="bold", color="#7c6af7")
ax.text(0, -0.2, f"Target: ₹{target_aov/1000:.0f}K", ha="center", fontsize=10, color="#aaaacc")
ax.text(0, -0.45, "Avg Order Value", ha="center", fontsize=11, color="#e0e0ff", fontweight="bold")
ax.set_xlim(-1.3, 1.3); ax.set_ylim(-0.7, 1.2); ax.axis("off"); ax.set_facecolor("#1a1a2e")
ax.set_title("KPI 1: AOV", color="#e0e0ff", fontsize=11)

# KPI 2: Retention Rate
ax = axes2[0, 1]
repeat = rfm[rfm["Frequency"] > 1].shape[0]
total_cust = rfm.shape[0]
retention = repeat / total_cust * 100
sizes = [retention, 100 - retention]
ax.pie(sizes, colors=["#00d4aa", "#2a2a4a"], startangle=90,
       wedgeprops=dict(width=0.55), counterclock=False)
ax.text(0, 0.1, f"{retention:.1f}%", ha="center", fontsize=20, fontweight="bold", color="#00d4aa")
ax.text(0, -0.25, "Retention Rate", ha="center", fontsize=10, color="#e0e0ff")
ax.text(0, -0.55, "Target: 20%", ha="center", fontsize=9, color="#ff6b9d")
ax.set_title("KPI 2: Customer Retention", color="#e0e0ff", fontsize=11)

# KPI 3: Segment Revenue Share
ax = axes2[0, 2]
seg_rev2 = rfm.groupby("Segment")["Monetary"].sum()
wedges, texts, autotexts = ax.pie(
    seg_rev2.values, labels=seg_rev2.index, autopct="%1.1f%%",
    colors=[SEG_COLORS[s] for s in seg_rev2.index],
    startangle=90, wedgeprops=dict(width=0.55), pctdistance=0.78)
for t in texts + autotexts:
    t.set_color("#e0e0ff"); t.set_fontsize(8)
ax.set_title("KPI 3: Revenue by Segment", color="#e0e0ff", fontsize=11)

# KPI 4: Electronics Dominance
ax = axes2[1, 0]
cat_rev = df.groupby("category")["total_sales"].sum().sort_values(ascending=False)
colors_c = ["#7c6af7" if c == "Electronics" else "#2a2a4a" for c in cat_rev.index]
bars = ax.bar(cat_rev.index, cat_rev.values / 1e7, color=colors_c, edgecolor="#0f0f1a")
ax.set_title("KPI 4: Electronics Dominance", color="#e0e0ff", fontsize=11)
ax.set_xlabel("Category"); ax.set_ylabel("Revenue (₹ Crore)")
ax.tick_params(axis="x", rotation=30)
ax.grid(True, axis="y")
elec_pct = cat_rev["Electronics"] / cat_rev.sum() * 100
ax.text(0, cat_rev.max() / 1e7 * 0.9, f"Electronics = {elec_pct:.1f}%",
        fontsize=10, color="#ffd166", fontweight="bold")

# KPI 5: High-Value Order Rate
ax = axes2[1, 1]
hv_threshold = df["total_sales"].quantile(0.75)
hv_count = (df["total_sales"] >= hv_threshold).sum()
hv_rev   = df[df["total_sales"] >= hv_threshold]["total_sales"].sum()
total_rev = df["total_sales"].sum()
ax.pie([hv_count, len(df) - hv_count],
       labels=[f"High-Value\n(≥₹{hv_threshold/1000:.0f}K)", "Standard"],
       autopct="%1.1f%%", colors=["#7c6af7", "#2a2a4a"],
       startangle=90, wedgeprops=dict(width=0.55), pctdistance=0.78)
ax.set_title("KPI 5: High-Value Order Rate", color="#e0e0ff", fontsize=11)
for text in ax.texts:
    text.set_color("#e0e0ff"); text.set_fontsize(9)

# KPI Summary table
ax = axes2[1, 2]
ax.axis("off")
kpi_table = [
    ["KPI", "Current", "Target", "Status"],
    ["AOV", "₹1,39,399", "₹1,60,000", "🟡 Near"],
    ["Retention", "5.5%", "20%", "🔴 Low"],
    ["Champion Rev", "32.6%", "Grow base", "🟡 Good"],
    ["Electronics", "36.4%", "30–40%", "🟢 Healthy"],
    ["HV Order Rate", "25.0%", "30%", "🟡 Near"],
]
tbl = ax.table(cellText=kpi_table[1:], colLabels=kpi_table[0],
               cellLoc="center", loc="center",
               colWidths=[0.38, 0.22, 0.22, 0.18])
tbl.auto_set_font_size(False)
tbl.set_fontsize(10)
for (r, c), cell in tbl.get_celld().items():
    cell.set_facecolor("#1a1a2e" if r % 2 == 0 else "#14142a")
    cell.set_edgecolor("#2a2a4a")
    cell.set_text_props(color="#e0e0ff")
    if r == 0:
        cell.set_facecolor("#7c6af7")
        cell.set_text_props(color="white", fontweight="bold")
ax.set_title("KPI Summary", color="#e0e0ff", fontsize=11)

plt.tight_layout(pad=2.5)
plt.savefig("kpi_monitoring.png", dpi=150, bbox_inches="tight", facecolor="#0f0f1a")
plt.close()
print("Saved: kpi_monitoring.png")


# =============================================================
# STEP 5 — SEGMENT PROFILES
# =============================================================
print("\n" + "=" * 60)
print("STEP 5: Segment Profiles")
print("=" * 60)
for seg in ["Champions", "Loyalists", "Potential", "At-Risk", "Lost"]:
    grp = rfm[rfm["Segment"] == seg]
    print(f"\n{'─'*50}")
    print(f"  {seg.upper()} ({len(grp)} customers)")
    print(f"  Avg Spend    : ₹{grp['Monetary'].mean():,.0f}")
    print(f"  Avg Recency  : {grp['Recency'].mean():.0f} days ago")
    print(f"  Avg Frequency: {grp['Frequency'].mean():.2f} orders")
    print(f"  Total Revenue: ₹{grp['Monetary'].sum():,.0f}")
    print(f"  Revenue Share: {grp['Monetary'].sum()/rfm['Monetary'].sum()*100:.1f}%")

print("\n✅ Task 3 Deep-Dive Complete!")
