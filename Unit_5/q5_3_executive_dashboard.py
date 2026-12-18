# ===============================================================
# Name        : Shivam Kumar
# Roll Number : RU-25-11678
# Section     : 3A
# Unit        : 5
# Question No : 5.3
# Title       : Executive Business Analytics Dashboard
# ===============================================================
"""Builds a 12-month business dataset and draws a 2x2 dashboard:
line plot, scatter plot, bar chart and histogram; saves dashboard.png."""

import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_FILE = os.path.join(BASE_DIR, "dashboard.png")


def build_data():
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    revenue = [520, 548, 590, 615, 640, 672, 700, 685, 725, 780, 840, 910]    # Rs. thousand
    expenses = [430, 445, 470, 488, 500, 520, 545, 540, 565, 600, 640, 690]
    ad_spend = [35, 38, 45, 48, 52, 58, 62, 57, 66, 75, 88, 95]
    df = pd.DataFrame({"Month": months, "Revenue": revenue, "Expenses": expenses, "Ad_Spend": ad_spend})
    df["Profit"] = df["Revenue"] - df["Expenses"]
    categories = {"Electronics": 1850, "Furniture": 1320, "Stationery": 760, "Apparel": 1480, "Grocery": 2100}
    rng = np.random.default_rng(42)
    order_values = np.clip(rng.normal(loc=1500, scale=550, size=400), 150, None)  # Rs.
    return df, categories, order_values


def thousands(x, _pos):
    return f"{x:,.0f}"


def main():
    df, categories, order_values = build_data()
    print(df.to_string(index=False))

    plt.style.use("seaborn-v0_8-whitegrid")
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Executive Business Dashboard - FY 2026", fontsize=20, fontweight="bold", color="#1f3a93")

    # (1) Line plot: revenue vs expenses
    ax = axes[0, 0]
    ax.plot(df["Month"], df["Revenue"], marker="o", linewidth=2.2, color="#2e8b57", label="Revenue")
    ax.plot(df["Month"], df["Expenses"], marker="s", linewidth=2.2, color="#d9534f", label="Expenses")
    ax.fill_between(df["Month"], df["Expenses"], df["Revenue"], color="#2e8b57", alpha=0.12)
    ax.set_title("Revenue vs Expenses", fontweight="bold")
    ax.set_xlabel("Month")
    ax.set_ylabel("Amount (Rs. thousand)")
    ax.yaxis.set_major_formatter(FuncFormatter(thousands))
    ax.legend(loc="upper left")

    # (2) Scatter plot: ad spend vs profit
    ax = axes[0, 1]
    sc = ax.scatter(df["Ad_Spend"], df["Profit"], c=range(12), cmap="viridis", s=90,
                    edgecolor="black", label="Monthly data")
    slope, intercept = np.polyfit(df["Ad_Spend"], df["Profit"], 1)
    xs = np.linspace(df["Ad_Spend"].min(), df["Ad_Spend"].max(), 50)
    ax.plot(xs, slope * xs + intercept, "--", color="#ff8c00", linewidth=2, label="Trend line")
    ax.set_title("Ad Spend vs Profit", fontweight="bold")
    ax.set_xlabel("Ad Spend (Rs. thousand)")
    ax.set_ylabel("Profit (Rs. thousand)")
    ax.legend(loc="upper left")
    cbar = fig.colorbar(sc, ax=ax)
    cbar.set_label("Month (0 = Jan, 11 = Dec)")

    # (3) Bar chart: category-wise sales
    ax = axes[1, 0]
    names = list(categories.keys())
    values = list(categories.values())
    bars = ax.bar(names, values, color=["#1f77b4", "#ff7f0e", "#2ca02c", "#9467bd", "#d62728"],
                  edgecolor="black", label="Annual sales")
    for bar, value in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, value + 25, f"{value:,}", ha="center", fontsize=9)
    ax.set_title("Category-wise Sales", fontweight="bold")
    ax.set_xlabel("Category")
    ax.set_ylabel("Sales (Rs. thousand)")
    ax.yaxis.set_major_formatter(FuncFormatter(thousands))
    ax.set_ylim(0, max(values) * 1.15)
    ax.legend(loc="upper left")

    # (4) Histogram: order-value distribution
    ax = axes[1, 1]
    ax.hist(order_values, bins=15, color="#4682b4", edgecolor="white", label="Orders")
    mean_value = order_values.mean()
    ax.axvline(mean_value, color="#d9534f", linestyle="--", linewidth=2, label=f"Mean = Rs. {mean_value:,.0f}")
    ax.set_title("Order Value Distribution", fontweight="bold")
    ax.set_xlabel("Order value (Rs.)")
    ax.set_ylabel("Number of orders")
    ax.xaxis.set_major_formatter(FuncFormatter(thousands))
    ax.legend(loc="upper right")

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(OUTPUT_FILE, dpi=150, bbox_inches="tight")
    print(f"\nDashboard saved as {OUTPUT_FILE}")
    plt.show()


if __name__ == "__main__":
    main()
