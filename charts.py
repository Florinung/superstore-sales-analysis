import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from matplotlib.ticker import PercentFormatter

plt.rcParams.update({"axes.labelsize":13,
                    "xtick.labelsize":11,
                    "ytick.labelsize":11,})

def format_k(x, pos):
    if abs(x) >= 1_000_000:
        return f"{x/1_000_000:.1f}M"
    if abs(x) >= 1_000:
        return f"{x/1_000:.0f}k"
    return f"{x:.0f}"
import streamlit as st

def sales_profit_trend(monthly_summary):
    fig, (ax1, ax2) = plt.subplots(nrows = 2, ncols = 1, figsize=(12, 8), sharex = True)
    ax1.plot(monthly_summary["order_month"].astype(str), monthly_summary["sales"], label="Sales", linewidth = 2.5, color = "blue")
    ax2.plot(monthly_summary["order_month"].astype(str), monthly_summary["profit"], label="Profit", linewidth = 2.5, color = "green")
    ax1.set_title("Monthly Sales Trend", fontsize = 18, fontweight = "bold")
    ax2.set_title("Monthly Profit", fontsize = 18, fontweight = "bold")
    ax1.set_ylabel("Sales")
    ax2.set_ylabel("Profit")
    ax1.grid(True, linestyle = "--", alpha = 0.3)
    ax2.grid(True, linestyle = "--", alpha = 0.3)
    fig.tight_layout()
    plt.subplots_adjust(hspace = 0.35)
    ax2.tick_params(axis="x", rotation=45)
    ticks = ax2.get_xticks()
    ax2.set_xticks(list(ticks[::6])+[ticks[-1]])
    ax1.yaxis.set_major_formatter(FuncFormatter(format_k))
    ax2.yaxis.set_major_formatter(FuncFormatter(format_k))
    st.pyplot(fig)
    plt.close(fig)

def plot_sales_by_category(category_summary):
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(category_summary["category"], category_summary["sales"], color = "steelblue")
    ax.set_title("Sales by Category", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("")
    ax.set_ylabel("Sales")
    ax.grid(axis = "y", linestyle = "--", alpha = 0.4)
    ax.yaxis.set_major_formatter(FuncFormatter(format_k))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def plot_profit_by_category(category_summary):
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(category_summary["category"], category_summary["profit"], color = "steelblue")
    ax.set_title("Profit by Category", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("")
    ax.set_ylabel("Profit")
    ax.grid(axis = "y", linestyle = "--", alpha = 0.4)
    ax.yaxis.set_major_formatter(FuncFormatter(format_k))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def plot_profit_margin_by_category(category_summary):
    fig, ax = plt.subplots(figsize = (8,5))
    ax.bar(category_summary["category"], category_summary["profit_margin"], color = "darkorange")
    ax.set_title("Profit Margin by Category", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("")
    ax.set_ylabel("Profit Margin (%)")
    ax.grid(axis = "y", linestyle = "--", alpha = 0.4)
    ax.yaxis.set_major_formatter(PercentFormatter(decimals=0))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def plot_sales_by_market(market_summary):
    fig, ax = plt.subplots(figsize = (9,5))
    ax.barh(market_summary["market"], market_summary["sales"], color = "steelblue")
    ax.set_title("Sales by Market", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("Sales")
    ax.set_ylabel("")
    ax.grid(axis = "x", linestyle = "--", alpha = 0.4)
    ax.xaxis.set_major_formatter(FuncFormatter(format_k))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def plot_profit_by_market(market_summary):
    fig, ax = plt.subplots(figsize = (9,5))
    ax.barh(market_summary["market"], market_summary["profit"], color = "steelblue")
    ax.set_title("Profit by Market", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("Profit")
    ax.set_ylabel("")
    ax.grid(axis = "x", linestyle = "--", alpha = 0.4)
    ax.xaxis.set_major_formatter(FuncFormatter(format_k))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def plot_profit_margin_by_market(market_summary):
    fig, ax = plt.subplots(figsize = (9,5))
    ax.barh(market_summary["market"], market_summary["profit_margin"], color = "darkorange")
    ax.set_title("Profit Margin by Market", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("Profit Margin (%)")
    ax.set_ylabel("")
    ax.grid(axis = "x", linestyle = "--", alpha = 0.4)
    ax.xaxis.set_major_formatter(PercentFormatter(decimals=0))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def plot_top10_sales(top10_sales):
    fig, ax = plt.subplots(figsize = (10,6))
    ax.barh(top10_sales["sub_category"], top10_sales["sales"], color = "steelblue")
    ax.set_title("Top 10 Subcategories by Sales", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("Sales")
    ax.set_ylabel("")
    ax.grid(axis = "x", linestyle = "--", alpha = 0.4)
    ax.xaxis.set_major_formatter(FuncFormatter(format_k))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def plot_top10_profit(top10_profit):
    fig, ax = plt.subplots(figsize = (10,6))
    ax.barh(top10_profit["sub_category"], top10_profit["profit"], color = "steelblue")
    ax.set_title("Top 10 Subcategories by Profit", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("Profit")
    ax.set_ylabel("")
    ax.grid(axis = "x", linestyle = "--", alpha = 0.4)
    ax.xaxis.set_major_formatter(FuncFormatter(format_k))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def plot_top10_profit_margin(top10_profit_margin):
    fig, ax = plt.subplots(figsize = (10,6))
    ax.barh(top10_profit_margin["sub_category"], top10_profit_margin["profit_margin"], color = "darkorange")
    ax.set_title("Top 10 Subcategories by Profit Margin", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("Profit Margin (%)")
    ax.set_ylabel("")
    ax.grid(axis = "x", linestyle = "--", alpha = 0.4)
    ax.xaxis.set_major_formatter(PercentFormatter(decimals=0))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def bottom10_profit_sub_category(bottom10_profit):
    fig, ax = plt.subplots(figsize = (10,6))
    colors = ["firebrick" if value < 0 else "steelblue" for value in bottom10_profit["profit"]]
    ax.barh(bottom10_profit["sub_category"], bottom10_profit["profit"], color = colors)
    ax.set_title("Bottom 10 Subcategories by Profit", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("Profit")
    ax.set_ylabel("")
    ax.grid(axis = "x", linestyle = "--", alpha = 0.4)
    ax.xaxis.set_major_formatter(FuncFormatter(format_k))
    ax.axvline(0, color = "black", linewidth = 1)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def plot_sales_by_ship_mode(ship_mode_summary ):
    fig, ax = plt.subplots(figsize = (8,5))
    ax.bar(ship_mode_summary["ship_mode"], ship_mode_summary["sales"], color = "steelblue")
    ax.set_title("Sales by Ship Mode", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("")
    ax.set_ylabel("Sales")
    ax.grid(axis = "y", linestyle = "--", alpha = 0.4)
    ax.yaxis.set_major_formatter(FuncFormatter(format_k))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def plot_profit_by_ship_mode(ship_mode_summary ):
    fig, ax = plt.subplots(figsize = (8,5))
    ax.bar(ship_mode_summary["ship_mode"], ship_mode_summary["profit"], color = "steelblue")
    ax.set_title("Profit by Ship Mode", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("")
    ax.set_ylabel("Profit")
    ax.grid(axis = "y", linestyle = "--", alpha = 0.4)
    ax.yaxis.set_major_formatter(FuncFormatter(format_k))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def plot_profit_margin_by_ship_mode(ship_mode_summary):
    fig, ax = plt.subplots(figsize = (8,5))
    ax.bar(ship_mode_summary["ship_mode"], ship_mode_summary["profit_margin"], color = "darkorange")
    ax.set_title("Profit Margin by Ship Mode", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("")
    ax.set_ylabel("Profit Margin (%)")
    ax.grid(axis = "y", linestyle = "--", alpha = 0.4)
    ax.yaxis.set_major_formatter(PercentFormatter(decimals=0))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def plot_discount_vs_profit(filtered_df):
    fig, ax = plt.subplots(figsize = (10,6))
    ax.scatter(filtered_df["discount"], filtered_df["profit"], alpha = 0.15)
    avg = filtered_df.groupby("discount")["profit"].mean()
    ax.plot(avg.index, avg.values, color = "red", linewidth = 2, label = "Average Profit")
    ax.legend()
    ax.set_title("Discount vs Profit", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("Discount")
    ax.set_ylabel("Profit")
    ax.grid(alpha = 0.3)
    ax.yaxis.set_major_formatter(FuncFormatter(format_k))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def plot_sales_by_segment(segment_summary):
    fig, ax = plt.subplots(figsize = (8,5))
    ax.bar(segment_summary["segment"], segment_summary["sales"], color = "steelblue")
    ax.set_title("Sales by Customer Segment", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("Customer Segment")
    ax.set_ylabel("Sales")
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.yaxis.set_major_formatter(FuncFormatter(format_k))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def plot_profit_by_segment(segment_summary):
    fig, ax = plt.subplots(figsize = (8,5))
    ax.bar(segment_summary["segment"], segment_summary["profit"], color = "steelblue")
    ax.set_title("Profit by Customer Segment", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("Customer Segment")
    ax.set_ylabel("Profit")
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.yaxis.set_major_formatter(FuncFormatter(format_k))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def plot_profit_margin_by_segment(segment_summary):
    fig, ax = plt.subplots(figsize = (8,5))
    ax.bar(segment_summary["segment"], segment_summary["profit_margin"], color = "darkorange")
    ax.set_title("Profit Margin by Customer Segment", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("Customer Segment")
    ax.set_ylabel("Profit Margin (%)")
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.yaxis.set_major_formatter(PercentFormatter(decimals=0))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def sales_by_year(year_summary):
    fig, ax = plt.subplots(figsize = (8,5))
    ax.plot(year_summary["order_date"], year_summary["sales"], marker = "o", linewidth = 2)
    ax.set_xticks(year_summary["order_date"])
    ax.set_title("Sales by Year", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("Year")
    ax.set_ylabel("Sales")
    ax.grid(axis="x", linestyle="--", alpha=0.4)
    ax.yaxis.set_major_formatter(FuncFormatter(format_k))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def profit_by_year(year_summary):
    fig, ax = plt.subplots(figsize = (8,5))
    ax.plot(year_summary["order_date"], year_summary["profit"], marker = "o", linewidth = 2)
    ax.set_xticks(year_summary["order_date"])
    ax.set_title("Profit by Year", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("Year")
    ax.set_ylabel("Profit")
    ax.grid(axis="x", linestyle="--", alpha=0.4)
    ax.yaxis.set_major_formatter(FuncFormatter(format_k))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def profit_margin_by_year(year_summary):
    fig, ax = plt.subplots(figsize = (8,5))
    ax.plot(year_summary["order_date"], year_summary["profit_margin"], marker = "o", linewidth = 2, color = "darkorange")
    ax.set_xticks(year_summary["order_date"])
    ax.set_title("Profit Margin by Year", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("Year")
    ax.set_ylabel("Profit Margin (%)")
    ax.grid(axis="x", linestyle="--", alpha=0.4)
    ax.yaxis.set_major_formatter(PercentFormatter(decimals=1))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def sales_by_region(sales_region):
    fig, ax = plt.subplots(figsize = (10,6))
    ax.barh(sales_region["region"], sales_region["sales"], color = "steelblue")
    ax.set_title("Sales by Region", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("Sales")
    ax.set_ylabel("Region")
    ax.grid(axis="x", linestyle="--", alpha=0.4)
    ax.xaxis.set_major_formatter(FuncFormatter(format_k))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def profit_by_region(profit_region):
    fig, ax = plt.subplots(figsize = (10,6))
    ax.barh(profit_region["region"], profit_region["profit"], color = "steelblue")
    ax.set_title("Profit by Region", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("Profit")
    ax.set_ylabel("Region")
    ax.grid(axis="x", linestyle="--", alpha=0.4)
    ax.xaxis.set_major_formatter(FuncFormatter(format_k))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

def margin_by_region(margin_region):
    fig, ax = plt.subplots(figsize = (10,6))
    ax.barh(margin_region["region"], margin_region["profit_margin"], color = "darkorange")
    ax.set_title("Profit Margin by Region", fontsize = 18, fontweight = "bold")
    ax.set_xlabel("Profit Margin (%)")
    ax.set_ylabel("Region")
    ax.grid(axis="x", linestyle="--", alpha=0.4)
    ax.xaxis.set_major_formatter(PercentFormatter(decimals=0))
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

