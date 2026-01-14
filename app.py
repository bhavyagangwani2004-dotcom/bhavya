import streamlit as st
import sqlite3
import pandas as pd

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="Food Delivery Demand & Revenue Analysis",
    layout="wide"
)

st.title("🍔 Food Delivery Demand & Revenue Analysis")
st.markdown(
    "SQL-based analytics dashboard to evaluate demand patterns and revenue potential across cities."
)

# -----------------------------
# Database Connection
# -----------------------------
@st.cache_data
def load_data(query):
    conn = sqlite3.connect("food_delivery_analysis.db")
    df = pd.read_sql(query, conn)
    conn.close()
    return df

# -----------------------------
# KPI Section
# -----------------------------
total_orders = load_data("SELECT COUNT(*) AS total_orders FROM food_orders")["total_orders"][0]
avg_order_value = load_data("SELECT ROUND(AVG(order_value),2) AS aov FROM food_orders")["aov"][0]
total_revenue = load_data("SELECT ROUND(SUM(order_value),2) AS revenue FROM food_orders")["revenue"][0]

col1, col2, col3 = st.columns(3)
col1.metric("Total Orders", f"{total_orders}")
col2.metric("Average Order Value (₹)", f"{avg_order_value}")
col3.metric("Total Revenue (₹)", f"{total_revenue}")

st.divider()

# -----------------------------
# Revenue by City
# -----------------------------
st.subheader("📍 Revenue & Demand by City")

city_df = load_data("""
    SELECT city,
           COUNT(order_id) AS total_orders,
           ROUND(SUM(order_value),2) AS total_revenue
    FROM food_orders
    GROUP BY city
    ORDER BY total_revenue DESC
""")

st.dataframe(city_df, use_container_width=True)

st.bar_chart(city_df.set_index("city")[["total_revenue"]])

# -----------------------------
# Average Order Value by City
# -----------------------------
st.subheader("💰 Average Order Value (AOV) by City")

aov_df = load_data("""
    SELECT city,
           ROUND(AVG(order_value),2) AS avg_order_value
    FROM food_orders
    GROUP BY city
    ORDER BY avg_order_value DESC
""")

st.bar_chart(aov_df.set_index("city"))

# -----------------------------
# Monthly Order Trend
# -----------------------------
st.subheader("📈 Monthly Order Trend")

trend_df = load_data("""
    SELECT substr(order_date, 1, 7) AS month,
           COUNT(order_id) AS total_orders
    FROM food_orders
    GROUP BY month
    ORDER BY month
""")

st.line_chart(trend_df.set_index("month"))

# -----------------------------
# Repeat Customers
# -----------------------------
st.subheader("🔁 Repeat Customers")

repeat_df = load_data("""
    SELECT COUNT(*) AS repeat_customers
    FROM (
        SELECT customer_id
        FROM food_orders
        GROUP BY customer_id
        HAVING COUNT(order_id) >= 3
    )
""")

st.metric("Repeat Customers (3+ orders)", repeat_df["repeat_customers"][0])

st.divider()

# -----------------------------
# Guesstimate Revenue Calculator
# -----------------------------
st.subheader("🧮 Revenue Estimation (Guesstimate)")

st.markdown("Estimate revenue potential for a **new city or locality** using assumptions.")

col1, col2, col3 = st.columns(3)
orders_per_user = col1.number_input("Avg Orders per User / Month", value=4, min_value=1)
avg_order_val = col2.number_input("Avg Order Value (₹)", value=350, min_value=100)
active_users = col3.number_input("Estimated Active Users", value=10000, step=1000)

estimated_revenue = orders_per_user * avg_order_val * active_users

st.success(f"💡 Estimated Monthly Revenue: ₹{estimated_revenue:,.0f}")

st.markdown(
    "_Note: This is an assumption-based estimate, not an exact prediction._"
)

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.markdown(
    "Built using **SQLite, Python, SQL & Streamlit** | Analytics-focused deployment"
)
