import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Sales Analytics Dashboard", layout="wide")
st.title("📊 Sales Data Cleaning & Visualization Dashboard")
st.caption("Internship Project")

df = pd.read_csv("data/cleaned_sales_data.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

st.sidebar.header("Filters")
regions = st.sidebar.multiselect("Region", sorted(df["Region"].unique()), default=sorted(df["Region"].unique()))
categories = st.sidebar.multiselect("Category", sorted(df["Category"].unique()), default=sorted(df["Category"].unique()))
filtered = df[df["Region"].isin(regions) & df["Category"].isin(categories)]

c1,c2,c3,c4 = st.columns(4)
c1.metric("Total Sales", f"₹{filtered['Sales'].sum():,.0f}")
c2.metric("Orders", f"{len(filtered):,}")
c3.metric("Average Order Value", f"₹{filtered['Sales'].mean():,.0f}")
c4.metric("Customers", f"{filtered['Customer_ID'].nunique():,}")

st.divider()

left,right = st.columns(2)
with left:
    st.subheader("Monthly Sales Trend")
    m = filtered.assign(Month=filtered["Order_Date"].dt.to_period("M").astype(str)).groupby("Month")["Sales"].sum()
    fig,ax = plt.subplots(figsize=(8,4))
    ax.plot(m.index, m.values, marker="o")
    ax.tick_params(axis="x", rotation=45)
    st.pyplot(fig)

with right:
    st.subheader("Sales by Category")
    g = filtered.groupby("Category")["Sales"].sum().sort_values()
    fig,ax = plt.subplots(figsize=(8,4))
    ax.barh(g.index, g.values)
    st.pyplot(fig)

left,right = st.columns(2)
with left:
    st.subheader("Sales by Region")
    g = filtered.groupby("Region")["Sales"].sum().sort_values()
    fig,ax = plt.subplots(figsize=(8,4))
    ax.barh(g.index, g.values)
    st.pyplot(fig)

with right:
    st.subheader("Payment Methods")
    g = filtered["Payment_Method"].value_counts().sort_values()
    fig,ax = plt.subplots(figsize=(8,4))
    ax.barh(g.index, g.values)
    st.pyplot(fig)

st.subheader("Cleaned Dataset Preview")
st.dataframe(filtered.head(50), use_container_width=True)
