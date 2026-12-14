"""Rebuild the charts from the CSVs in data/. Usage: python src/make_charts.py"""
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
y = pd.read_csv("data/yearly_results.csv")
t = pd.read_csv("data/campaign_test_romi.csv").set_index("campaign")
c = pd.read_csv("data/channel_new_customers_per_dollar.csv").set_index("channel")
BLUE, RED, GREY = "#1F5FBF", "#D64545", "#8A8F98"

fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(y.year, y.end_customers / 1e6, color=BLUE)
ax.set_ylabel("Customers at year end (millions)"); ax.set_xlabel("Year")
ax.set_ylim(0, 4.6)
for x, v in zip(y.year, y.end_customers / 1e6): ax.text(x, 0.15, f"{v:.2f}M", ha="center", fontsize=9, color="white", fontweight="bold")
ax2 = ax.twinx(); ax2.plot(y.year, y.romi, color=RED, marker="o"); ax2.axhline(2.5, color=GREY, ls="--", lw=1)
ax2.set_ylabel("ROMI"); ax2.set_ylim(0, 3.6); ax2.text(6.45, 2.55, "2.5 target", color=GREY, fontsize=8, ha="right")
ax.set_title("Customer base and return on marketing investment by year")
fig.tight_layout(); fig.savefig("charts/customers_and_romi.png", dpi=150); plt.close(fig)

best = t.max(axis=1).sort_values()
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(best.index, best.values, color=[BLUE if v >= 2 else GREY for v in best.values])
ax.axvline(2, color=RED, ls="--", lw=1); ax.text(2.05, 0, "launch rule: about 2", color=RED, fontsize=8)
ax.set_xlabel("Best estimated test ROMI in any year"); ax.set_title("Campaign A/B test results (estimated ROMI)")
fig.tight_layout(); fig.savefig("charts/campaign_test_romi.png", dpi=150); plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 4))
for name, row in c.iterrows(): ax.plot(range(1, 6), row.values, marker="o", label=name)
ax.set_xticks(range(1, 6)); ax.set_xlabel("Year"); ax.set_ylabel("New customers per extra dollar")
ax.set_title("Channel regression coefficients by year"); ax.legend(fontsize=8, ncol=2)
fig.tight_layout(); fig.savefig("charts/channel_coefficients.png", dpi=150); plt.close(fig)
print("charts written")
