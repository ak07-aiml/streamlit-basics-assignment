import streamlit as st
import pandas as pd

# -------------------------------
# Title & Subheader
# -------------------------------
st.title("📊 Sales Summary Dashboard")
st.subheader("Filter sales data by category")

# -------------------------------
# Hardcoded Dataset
# -------------------------------
data = {
    "Product": ["Laptop", "Shirt", "Phone", "Shoes", "Tablet", "Sandals", "Active Wears"],
    "Category": ["Electronics", "Clothing", "Electronics", "Footwear", "Electronics", "Footwear", "Clothing"],
    "Sales": [50000, 5000, 30000, 4000, 15000, 1250, 2500]
}

df = pd.DataFrame(data)

# -------------------------------
# Sidebar Filter (Task 2)
# -------------------------------
st.sidebar.header("Filter Options")

selected_category = st.sidebar.selectbox(
    "Select Category",
    df["Category"].unique()
)

# -------------------------------
# Filter Data
# -------------------------------
filtered_df = df[df["Category"] == selected_category]

# -------------------------------
# Display Table (Task 1)
# -------------------------------
st.write(f"### Filtered Data for: {selected_category}")
st.dataframe(filtered_df)

# -------------------------------
# Line Chart (Task 2)
# -------------------------------
st.write("### Sales Trend")
st.line_chart(filtered_df["Sales"])