import streamlit as st
import pandas as pd
def format_number(value):
    if value >= 1_000_000:
        return f"${value / 1_000_000:.2f}M"
    elif value >= 1_000:
        return f"${value / 1_000:.2f}K"
    else:
        return f"${value:.2f}"
st.title("Superstore Sales Dashboard")
st.write("Interactive dashboard for exploring Superstore sales performance, profitability and customer trends.")
@st.cache_data
def load_data():
    df = pd.read_csv("SuperStoreOrders.csv")
    # Convert sales from text to numeric values
    df["sales"] = df["sales"].str.replace(",", "", regex=True)
    df["sales"] = pd.to_numeric(df["sales"])
    # Convert dates from object to datetime format
    df["order_date"] = pd.to_datetime(df["order_date"], format = 'mixed', dayfirst=True)
    df["ship_date"] = pd.to_datetime(df["ship_date"], format = 'mixed', dayfirst=True)
    df["order_month"] = df["order_date"].dt.to_period(freq="M")
    return df
df=load_data()

years = ["All"] + sorted(df["year"].unique().tolist())
markets = ["All"] + sorted(df["market"].unique().tolist())
regions = ["All"] + sorted(df["region"].unique().tolist())
categories = ["All"] + sorted(df["category"].unique().tolist())
filter_col1, filter_col2, filter_col3, filter_col4 = st.columns(4)
with filter_col1:
    selected_year = st.selectbox("Select Year", years)
with filter_col2:
    selected_market = st.selectbox("Select Market", markets)
with filter_col3:
    selected_region = st.selectbox("Select Region", regions)
with filter_col4:
    selected_category = st.selectbox("Select Category", categories)
filtered_df = df
if selected_year != "All":
    filtered_df = filtered_df[filtered_df["year"] == selected_year]
if selected_market != "All":
    filtered_df = filtered_df[filtered_df["market"] == selected_market]
if selected_region != "All":
    filtered_df = filtered_df[filtered_df["region"] == selected_region]
if selected_category != "All":
    filtered_df = filtered_df[filtered_df["category"] == selected_category]
if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()
total_sales = filtered_df["sales"].sum()
total_profit = filtered_df["profit"].sum()
profit_margin = (total_profit / total_sales) * 100
total_orders = filtered_df["order_id"].nunique()
st.write(f"Dataset contains {len(df):,} rows and {len(df.columns)} columns.")
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric(label="Total Sales", value=format_number(total_sales))
with col2:
    st.metric(label="Total Profit", value=format_number(total_profit))
with col3:
    st.metric(label="Profit Margin", value=f"{profit_margin:,.2f}%")
with col4:
    st.metric(label="Orders", value=f"{total_orders:,}")

from charts import (sales_profit_trend, plot_sales_by_category, plot_profit_by_category, plot_profit_margin_by_category,
                    plot_sales_by_market, plot_profit_by_market, plot_profit_margin_by_market, plot_top10_sales, plot_top10_profit,
                    plot_top10_profit_margin, bottom10_profit_sub_category, plot_sales_by_ship_mode, plot_profit_by_ship_mode,
                    plot_profit_margin_by_ship_mode, plot_discount_vs_profit, plot_sales_by_segment, plot_profit_by_segment,
                    plot_profit_margin_by_segment, sales_by_year, profit_by_year, profit_margin_by_year, sales_by_region,
                    profit_by_region, margin_by_region)

st.header("Time Analysis")
monthly_summary = (filtered_df.groupby(["order_month"]).agg({"sales": "sum", "profit": "sum"}).reset_index())
sales_profit_trend(monthly_summary)

st.header("Category Analysis")
category_summary = (filtered_df.groupby("category").agg({"sales": "sum", "profit": "sum"}).reset_index())
category_summary["profit_margin"] = (category_summary["profit"] / category_summary["sales"]) * 100
col1, col2, col3 = st.columns(3)
with col1:
    plot_sales_by_category(category_summary)
with col2:
    plot_profit_by_category(category_summary)
with col3:
    plot_profit_margin_by_category(category_summary)

st.header("Market Analysis")
market_summary = (filtered_df.groupby("market").agg({"sales": "sum", "profit": "sum"}).reset_index())
market_summary["profit_margin"] = (market_summary["profit"] / market_summary["sales"]) * 100
market_summary = market_summary.sort_values("sales", ascending = True)
col1, col2, col3 = st.columns(3)
with col1:
    plot_sales_by_market(market_summary)
with col2:
    plot_profit_by_market(market_summary)
with col3:
    plot_profit_margin_by_market(market_summary)

st.header("Sub-category Analysis")
subcategory_summary = (filtered_df.groupby("sub_category").agg({"sales": "sum", "profit": "sum"}).reset_index())
subcategory_summary["profit_margin"] = (subcategory_summary["profit"] / subcategory_summary["sales"]) * 100
top10_sales = subcategory_summary.sort_values("sales", ascending = False).head(10)
top10_sales = top10_sales.sort_values("sales")
top10_profit = subcategory_summary.sort_values("profit", ascending = False).head(10)
top10_profit = top10_profit.sort_values("profit")
top10_profit_margin = subcategory_summary.sort_values("profit_margin", ascending = False).head(10)
top10_profit_margin = top10_profit_margin.sort_values("profit_margin")
bottom10_profit = subcategory_summary.sort_values("profit").head(10)
bottom10_profit = bottom10_profit.sort_values("profit")
col1, col2 = st.columns(2)
with col1:
    plot_top10_sales(top10_sales)
with col2:
    plot_top10_profit(top10_profit)
col1, col2 = st.columns(2)
with col1:
    plot_top10_profit_margin(top10_profit_margin)
with col2:
    bottom10_profit_sub_category(bottom10_profit)

st.header("Shipping Analysis")
ship_mode_summary = (filtered_df.groupby("ship_mode").agg(sales = ("sales", "sum"),
                                                          profit = ("profit", "sum")).reset_index())
ship_mode_summary = ship_mode_summary.sort_values("profit")
ship_mode_summary ["profit_margin"] = (ship_mode_summary ["profit"] / ship_mode_summary ["sales"]) *100

col1, col2, col3 = st.columns(3)
with col1:
    plot_sales_by_ship_mode(ship_mode_summary)
with col2:
    plot_profit_by_ship_mode(ship_mode_summary)
with col3:
    plot_profit_margin_by_ship_mode(ship_mode_summary)

st.header("Discount Analysis")
plot_discount_vs_profit(filtered_df)

st.header("Segment Analysis")
segment_summary = (filtered_df.groupby("segment").agg(sales = ("sales", "sum"),
                                                      profit = ("profit", "sum")).reset_index())
segment_summary["profit_margin"] = (segment_summary["profit"] / segment_summary["sales"]) * 100
col1, col2, col3 = st.columns(3)
with col1:
    plot_sales_by_segment(segment_summary)
with col2:
    plot_profit_by_segment(segment_summary)
with col3:
    plot_profit_margin_by_segment(segment_summary)

st.header("Year Analysis")
year_summary = (filtered_df.groupby(filtered_df["order_date"].dt.year).agg(sales  = ("sales", "sum"),
                                                                           profit = ("profit", "sum")).reset_index())
year_summary["profit_margin"] = (year_summary["profit"] / year_summary["sales"]) * 100
col1, col2, col3 = st.columns(3)
with col1:
    sales_by_year(year_summary)
with col2:
    profit_by_year(year_summary)
with col3:
    profit_margin_by_year(year_summary)

st.header("Region Analysis")
region_summary = (filtered_df.groupby("region").agg(sales = ("sales", "sum"),
                                                      profit = ("profit", "sum")).reset_index())
region_summary["profit_margin"] = (region_summary["profit"] / region_summary["sales"]) * 100
sales_region = region_summary.sort_values("sales", ascending = False)

profit_region = region_summary.sort_values("profit", ascending = False)

margin_region = region_summary.sort_values("profit_margin", ascending = False)

col1, col2, col3 = st.columns(3)
with col1:
    sales_by_region(sales_region)
with col2:
    profit_by_region(profit_region)
with col3:
    margin_by_region(margin_region)