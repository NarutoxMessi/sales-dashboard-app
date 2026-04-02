# sales_app.py

import streamlit as st
import pandas as pd

# Title and Subheader
st.title("📊 Sales Dashboard App")
st.subheader("Filter and view product sales by category")

# Create a sample DataFrame
data = {
    "Product": ["Laptop", "Shirt", "Mobile", "Shoes", "Tablet"],
    "Category": ["Electronics", "Clothing", "Electronics", "Footwear", "Electronics"],
    "Sales": [50000, 2000, 30000, 4000, 25000]
}

df = pd.DataFrame(data)

# Category filter
categories = df["Category"].unique()
selected_category = st.selectbox("Select Category", ["All"] + list(categories))

# Filter DataFrame
if selected_category == "All":
    filtered_df = df
else:
    filtered_df = df[df["Category"] == selected_category]

# Display DataFrame
st.dataframe(filtered_df)
