import streamlit as st
import pandas as pd
import plotly.express as px

st.title("AI Dashboard")

df = pd.read_csv("superstore.csv")

# Data Cleaning
df = df.drop_duplicates()

st.header("Dataset Overview")
st.dataframe(df)

st.header("Dataset Shape")
st.write("Rows:", df.shape[0])
st.write("Columns:", df.shape[1])

# KPIs
st.header("Key Metrics")
st.header("Missing Values Analysis")
st.write(df.isnull().sum())
st.header("Statistical Summary")
st.write(df.describe(include="all"
                     ))

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Sales", df["Sales"].sum())

with col2:
    st.metric("Total Profit", df["Profit"].sum())

with col3:
    st.metric("Total Orders", len(df))

# Filter
category = st.selectbox(
    "Select Category",
    df["Category"].unique()
)

filtered_df = df[df["Category"] == category]

st.subheader("Filtered Data")
st.dataframe(filtered_df)

# Visualization 1
fig1 = px.bar(
    df,
    x="Category",
    y="Sales",
    title="Sales by Category"
)
st.plotly_chart(fig1)

# Visualization 2
fig2 = px.pie(
    df,
    names="Category",
    values="Sales",
    title="Sales Distribution"
)
st.plotly_chart(fig2)

# Visualization 3
fig3 = px.scatter(
    df,
    x="Sales",
    y="Profit",
    color="Category",
    title="Sales vs Profit"
)
st.plotly_chart(fig3)

# Visualization 4
fig4 = px.histogram(
    df,
    x="Sales",
    title="Sales Histogram"
)
st.plotly_chart(fig4)

# Visualization 5
fig5 = px.box(
    df,
    y="Profit",
    title="Profit Distribution"
)
st.plotly_chart(fig5)