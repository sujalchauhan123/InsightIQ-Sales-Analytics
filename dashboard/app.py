from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="InsightIQ Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load dataset
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "Data" / "superstore_sales.csv"

df = pd.read_csv(DATA_PATH)
print("Dataset shape:", df.shape)
print("\nCategory counts:")
print(df["Category"].value_counts())
# Convert Order Date into date format
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
)

# Dashboard title
st.title("📊 InsightIQ – Sales Analytics Dashboard")
st.write("An interactive dashboard to explore sales performance.")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

regions = ["All"] + sorted(df["Region"].dropna().unique().tolist())
selected_region = st.sidebar.selectbox("Select Region", regions)

categories = ["All"] + sorted(df["Category"].dropna().unique().tolist())
selected_category = st.sidebar.selectbox("Select Category", categories)

# Apply filters
filtered_df = df.copy()

if selected_region != "All":
    filtered_df = filtered_df[
        filtered_df["Region"] == selected_region
    ]

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["Category"] == selected_category
    ]

# KPI calculations
total_sales = filtered_df["Sales"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_customers = filtered_df["Customer ID"].nunique()

# KPI cards
st.subheader("Key Performance Indicators")

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Orders", f"{total_orders:,}")
col3.metric("Total Customers", f"{total_customers:,}")

st.divider()

# Monthly sales trend
st.subheader("📈 Monthly Sales Trend")

monthly_sales = (
    filtered_df.dropna(subset=["Order Date"])
    .groupby(filtered_df.dropna(subset=["Order Date"])["Order Date"].dt.to_period("M"))["Sales"]
    .sum()
    .reset_index()
)

monthly_sales["Order Date"] = monthly_sales["Order Date"].astype(str)

if not monthly_sales.empty:
    fig1 = px.line(
        monthly_sales,
        x="Order Date",
        y="Sales",
        markers=True,
        title="Monthly Sales"
    )
    st.plotly_chart(fig1, use_container_width=True)
else:
    st.info("No date data available for this selection.")

# Category and region charts
col4, col5 = st.columns(2)

with col4:
    st.subheader("Sales by Category")

    category_sales = (
        filtered_df.groupby("Category")["Sales"]
        .sum()
        .reset_index()
    )

    fig2 = px.bar(
        category_sales,
        x="Category",
        y="Sales",
        color="Category",
        title="Category-wise Sales"
    )

    st.plotly_chart(fig2, use_container_width=True)

with col5:
    st.subheader("Sales by Region")

    region_sales = (
        filtered_df.groupby("Region")["Sales"]
        .sum()
        .reset_index()
    )

    fig3 = px.pie(
        region_sales,
        names="Region",
        values="Sales",
        title="Region-wise Sales"
    )

    st.plotly_chart(fig3, use_container_width=True)

# Raw data preview
st.divider()
st.subheader("Dataset Preview")

st.dataframe(filtered_df.head(20), use_container_width=True)

st.caption("InsightIQ | Week 1 Sales Analytics Project")
