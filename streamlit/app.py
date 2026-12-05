
import streamlit as st
import pandas as pd

from database import engine

from queries import (
    SALES_OVERVIEW_QUERY,
    MONTHLY_SALES_QUERY,
    SALES_BY_STATUS_QUERY,
    TOP_CATEGORIES_QUERY,
    TOP_PRODUCTS_QUERY,
    TOP_REVENUE_PRODUCTS_QUERY,
    TOP_CUSTOMERS_QUERY,
    REPEAT_CUSTOMERS_QUERY,
    CUSTOMER_STATE_QUERY,
    CUSTOMER_STATE_PERCENTAGE_QUERY,
    SELLER_STATE_QUERY,
    TOP_SELLERS_REVENUE_QUERY,
    TOP_SELLERS_BY_ORDERS_QUERY,
    SELLER_PERFORMANCE_QUERY,
    DELIVERY_OVERVIEW_QUERY,
    DELIVERY_STATUS_QUERY,
    DELIVERY_PERFORMANCE_QUERY,
    TOP_CATEGORIES_BY_ORDERS_QUERY, 
    REVIEW_SCORE_DISTRIBUTION_QUERY,
    CATEGORY_REVIEW_SCORE_QUERY,
    MONTHLY_REVIEW_TRENDS_QUERY,
    REVIEW_BY_ORDER_STATUS_QUERY,
    REVIEW_BY_PAYMENT_QUERY,
    REVIEW_BY_DELIVERY_DELAY_QUERY,
    REVIEW_CATEGORY_SATISFACTION_QUERY,
    OVERALL_BUSINESS_PERFORMANCE_QUERY,
)


# ==========================================
# PRODUCT ANALYSIS
# ==========================================

st.header("PRODUCT ANALYSIS")


# ==========================================
# QUERY 4: TOP PRODUCT CATEGORIES
# ==========================================

st.subheader("Query 4: Top Product Categories")

df_top_categories = pd.read_sql(
    TOP_CATEGORIES_QUERY, engine
)

st.dataframe(
    df_top_categories,
    width="stretch",
    hide_index=True
)

st.bar_chart(
    df_top_categories,
    x="product_category",
    y="total_orders"
)

# ==========================================
# CUSTOMER ANALYSIS
# ==========================================

st.header("CUSTOMER ANALYSIS")

# ==========================================
# QUERY 7: TOP 10 CUSTOMERS BY SPENDING
# ==========================================

st.subheader("Query 7: Top 10 Customers by Spending")

df_top_customers = pd.read_sql(
    TOP_CUSTOMERS_QUERY, engine
)

st.dataframe(
    df_top_customers,
    width="stretch",
    hide_index=True
)


# ==========================================
# QUERY 8: REPEAT VS NEW CUSTOMERS
# ==========================================

st.subheader("Query 8: Repeat vs New Customers")

df_repeat_customers = pd.read_sql(
    REPEAT_CUSTOMERS_QUERY, engine
)

st.dataframe(
    df_repeat_customers,
    width="stretch",
    hide_index=True
)

# ==========================================
# QUERY 10: CUSTOMER DISTRIBUTION BY STATE (%)
# ==========================================

st.subheader("Query 10: Customer Distribution by State (%)")

df_customer_state_percentage = pd.read_sql(
    CUSTOMER_STATE_PERCENTAGE_QUERY, engine
)

st.dataframe(df_customer_state_percentage, width="stretch")

st.bar_chart(
    df_customer_state_percentage,
    x="customer_state",
    y="customer_percentage"
)


# ==========================================
# QUERY 11: SELLER DISTRIBUTION BY STATE
# ==========================================

st.subheader("Query 11: Seller Distribution by State")

df_seller_state = pd.read_sql(
    SELLER_STATE_QUERY, engine
)

st.dataframe(df_seller_state, width="stretch")

st.bar_chart(
    df_seller_state,
    x="seller_state",
    y="total_sellers"
)


# ==========================================
# QUERY 12: TOP 10 SELLERS BY REVENUE
# ==========================================

st.subheader("Query 12: Top 10 Sellers by Revenue")

df_top_sellers_revenue = pd.read_sql(
    TOP_SELLERS_REVENUE_QUERY, engine
)

st.dataframe(df_top_sellers_revenue, width="stretch")

st.bar_chart(
    df_top_sellers_revenue,
    x="seller_id",
    y="total_revenue"
)


# ==========================================
# QUERY 13: TOP 10 SELLERS BY NUMBER OF ORDERS
# ==========================================

st.subheader("Query 13: Top 10 Sellers by Number of Orders")

df_top_sellers_orders = pd.read_sql(
    TOP_SELLERS_BY_ORDERS_QUERY, engine
)

st.dataframe(df_top_sellers_orders, width="stretch")

st.bar_chart(
    df_top_sellers_orders,
    x="seller_id",
    y="total_orders"
)


# ==========================================
# QUERY 14: SELLER PERFORMANCE ANALYSIS
# ==========================================

st.subheader("Query 14: Seller Performance Analysis")

df_seller_performance = pd.read_sql(
    SELLER_PERFORMANCE_QUERY, engine
)

st.dataframe(df_seller_performance, width="stretch")

st.bar_chart(
    df_seller_performance.head(10),
    x="seller_id",
    y="total_revenue"
)


# ==========================================
# QUERY 15: OVERALL DELIVERY PERFORMANCE
# ==========================================

st.header("DELIVERY ANALYSIS")

st.subheader("Query 15: Overall Delivery Performance")

df_delivery_overview = pd.read_sql(
    DELIVERY_OVERVIEW_QUERY, engine
)

st.dataframe(df_delivery_overview, width="stretch")


# ==========================================
# QUERY 16: DELIVERY STATUS DISTRIBUTION
# ==========================================

st.subheader("Query 16: Delivery Status Distribution")

df_delivery_status = pd.read_sql(
    DELIVERY_STATUS_QUERY, engine
)

st.dataframe(df_delivery_status, width="stretch")

st.bar_chart(
    df_delivery_status.set_index("delivery_status")
)


# ==========================================
# QUERY 17: DELIVERY PERFORMANCE ANALYSIS
# ==========================================

st.subheader("Query 17: Delivery Performance Analysis")

df_delivery_performance = pd.read_sql(
    DELIVERY_PERFORMANCE_QUERY, engine
)

st.dataframe(df_delivery_performance, width="stretch")


# ==========================================
# QUERY 18: DELIVERY STATUS DISTRIBUTION
# ==========================================

st.subheader("Query 18: Delivery Status Distribution")

df_delivery_status_18 = pd.read_sql(
    DELIVERY_STATUS_QUERY, engine
)

st.dataframe(df_delivery_status_18, width="stretch")

st.bar_chart(
    df_delivery_status_18.set_index("delivery_status")["total_orders"]
)


# ==========================================
# QUERY 19: AVERAGE DELIVERY TIME BY PRODUCT CATEGORY
# ==========================================

st.subheader("Query 19: Average Delivery Time by Product Category")

# Get one-hot encoded category columns from products table

product_columns = pd.read_sql(
    "SHOW COLUMNS FROM products", engine
)

category_columns = [
    col for col in product_columns["Field"]
    if col.startswith("product_cat_")
]

# Reconstruct category names dynamically

category_case = "CASE " + " ".join(
    f"WHEN p.`{col}` = 1 THEN '{col.replace('product_cat_', '').replace('_', ' ')}'"
    for col in category_columns
) + " ELSE 'Unknown' END"

# SQL query

CATEGORY_DELIVERY_TIME_QUERY = f"""
SELECT
    product_category,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(AVG(delivery_days), 2) AS average_delivery_days
FROM (
    SELECT
        o.order_id,
        o.delivery_days,
        {category_case} AS product_category
    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    JOIN products p
        ON oi.product_id = p.product_id
    WHERE o.order_status_delivered = 1
) AS category_delivery
GROUP BY product_category
ORDER BY average_delivery_days DESC
LIMIT 10;
"""

df_category_delivery_time = pd.read_sql(
    CATEGORY_DELIVERY_TIME_QUERY, engine
)

st.dataframe(df_category_delivery_time, width="stretch")

st.bar_chart(
    df_category_delivery_time,
    x="product_category",
    y="average_delivery_days"
)


# ==========================================
# QUERY 20: TOP PRODUCT CATEGORIES BY ORDERS
# ==========================================

st.subheader("Query 20: Top 10 Product Categories by Orders")

df_top_categories_orders = pd.read_sql(
    TOP_CATEGORIES_BY_ORDERS_QUERY, engine
)

st.dataframe(
    df_top_categories_orders,
    width="stretch"
)

st.bar_chart(
    df_top_categories_orders,
    x="product_category",
    y="total_orders"
)


# ==========================================
# QUERY 21: CUSTOMER REVIEW SCORE DISTRIBUTION
# ==========================================

st.header("CUSTOMER EXPERIENCE ANALYSIS")

st.subheader("Query 21: Customer Review Score Distribution")

df_review_score = pd.read_sql(
    REVIEW_SCORE_DISTRIBUTION_QUERY,
    engine
)

st.dataframe(
    df_review_score,
    width="stretch"
)

st.bar_chart(
    df_review_score,
    x="review_score",
    y="total_reviews"
)


# ==========================================
# QUERY 22: AVERAGE REVIEW SCORE BY CATEGORY
# ==========================================

st.subheader("Query 22: Average Review Score by Product Category")

df_category_review = pd.read_sql(
    CATEGORY_REVIEW_SCORE_QUERY,
    engine
)

st.dataframe(
    df_category_review,
    width="stretch"
)

st.bar_chart(
    df_category_review,
    x="product_category",
    y="average_review_score"
)


# ==========================================
# QUERY 23: MONTHLY CUSTOMER REVIEW TRENDS
# ==========================================

st.subheader("Query 23: Monthly Customer Review Trends")

df_monthly_reviews = pd.read_sql(
    MONTHLY_REVIEW_TRENDS_QUERY,
    engine
)

st.dataframe(
    df_monthly_reviews,
    width="stretch"
)

st.line_chart(
    df_monthly_reviews.set_index("review_month")[
        "total_reviews"
    ]
)

st.line_chart(
    df_monthly_reviews.set_index("review_month")[
        "average_review_score"
    ]
)

# ==========================================
# QUERY 24: REVIEW SCORE BY ORDER STATUS
# ==========================================

st.subheader("Query 24: Review Score by Order Status")

df_review_order_status = pd.read_sql(
    REVIEW_BY_ORDER_STATUS_QUERY,
    engine
)

st.dataframe(
    df_review_order_status,
    width="stretch"
)

st.bar_chart(
    df_review_order_status,
    x="order_status",
    y="average_review_score"
)



# ==========================================
# QUERY 25: REVIEW SCORE BY CUSTOMER STATE
# ==========================================

st.subheader("Query 25: Review Score by Customer State")

# Identify one-hot encoded customer state columns
customer_columns = pd.read_sql(
    "SHOW COLUMNS FROM customers", engine
)

state_columns = [
    col for col in customer_columns["Field"]
    if col.startswith("customer_state_")
]

# Reconstruct customer state dynamically
state_case = "CASE " + " ".join(
    f"WHEN c.`{col}` = 1 THEN '{col.replace('customer_state_', '')}'"
    for col in state_columns
) + " ELSE 'Unknown' END"

# SQL query
REVIEW_BY_STATE_QUERY = f"""
SELECT
    customer_state,
    COUNT(*) AS total_reviews,
    ROUND(AVG(review_score), 2) AS average_review_score,
    SUM(CASE
        WHEN review_score = 5 THEN 1 ELSE 0
    END) AS five_star_reviews,
    SUM(CASE
        WHEN review_score <= 2 THEN 1 ELSE 0
    END) AS low_score_reviews
FROM (
    SELECT
        r.review_score,
        {state_case} AS customer_state
    FROM order_reviews r
    JOIN orders o
        ON r.order_id = o.order_id
    JOIN customers c
        ON o.customer_id = c.customer_id
) AS customer_reviews
GROUP BY customer_state
ORDER BY average_review_score DESC;
"""

df_review_by_state = pd.read_sql(
    REVIEW_BY_STATE_QUERY, engine
)

st.dataframe(
    df_review_by_state,
    width="stretch"
)

st.bar_chart(
    df_review_by_state,
    x="customer_state",
    y="average_review_score"
)


# ==========================================
# QUERY 26: REVIEW SCORE BY PAYMENT TYPE
# ==========================================

st.subheader("Query 26: Review Score by Payment Type")

df_review_by_payment = pd.read_sql(
    REVIEW_BY_PAYMENT_QUERY,
    engine
)

st.dataframe(
    df_review_by_payment,
    width="stretch",
    hide_index=True
)

st.bar_chart(
    df_review_by_payment,
    x="payment_type",
    y="average_review_score"
)


# ==========================================
# QUERY 27: DELIVERY DELAY VS REVIEW SCORE
# ==========================================

st.subheader("Query 27: Delivery Delay vs Review Score")

df_review_by_delivery_delay = pd.read_sql(
    REVIEW_BY_DELIVERY_DELAY_QUERY,
    engine
)

st.dataframe(
    df_review_by_delivery_delay,
    width="stretch",
    hide_index=True
)

st.bar_chart(
    df_review_by_delivery_delay,
    x="delivery_category",
    y="average_review_score"
)

st.bar_chart(
    df_review_by_delivery_delay,
    x="delivery_category",
    y="total_reviews"
)


# ==========================================
# QUERY 28: PRODUCT CATEGORY REVIEW SATISFACTION
# ==========================================

st.subheader("Query 28: Review Satisfaction by Product Category")

df_review_category_satisfaction = pd.read_sql(
    REVIEW_CATEGORY_SATISFACTION_QUERY,
    engine
)

st.dataframe(
    df_review_category_satisfaction,
    width="stretch",
    hide_index=True
)

st.bar_chart(
    df_review_category_satisfaction,
    x="product_category",
    y="five_star_percentage"
)

st.bar_chart(
    df_review_category_satisfaction,
    x="product_category",
    y="low_score_percentage"
)


# ==========================================
# QUERY 29: REVIEW SCORE BY CUSTOMER STATE
# ==========================================

customer_columns = pd.read_sql("SHOW COLUMNS FROM customers", engine)

state_columns = [
    col for col in customer_columns["Field"]
    if col.startswith("customer_state_")
]

state_case = "CASE " + " ".join(
    f"WHEN c.`{col}` = 1 THEN '{col.replace('customer_state_', '')}'"
    for col in state_columns
) + " ELSE 'Unknown' END"

REVIEW_BY_CUSTOMER_STATE_QUERY = f"""
SELECT
    customer_state,
    COUNT(*) AS total_reviews,
    ROUND(AVG(review_score), 2) AS average_review_score,
    SUM(CASE WHEN review_score = 5 THEN 1 ELSE 0 END)
        AS five_star_reviews,
    SUM(CASE WHEN review_score <= 2 THEN 1 ELSE 0 END)
        AS low_score_reviews
FROM (
    SELECT
        r.review_id,
        r.review_score,
        {state_case} AS customer_state
    FROM order_reviews r
    JOIN orders o
        ON r.order_id = o.order_id
    JOIN customers c
        ON o.customer_id = c.customer_id
) AS state_reviews
GROUP BY customer_state
ORDER BY average_review_score DESC;
"""

df_review_by_customer_state = pd.read_sql(
    REVIEW_BY_CUSTOMER_STATE_QUERY,
    engine
)

st.subheader("Query 29: Review Score by Customer State")

st.dataframe(
    df_review_by_customer_state,
    width="stretch",
    hide_index=True
)

st.bar_chart(
    df_review_by_customer_state,
    x="customer_state",
    y="average_review_score"
)

st.bar_chart(
    df_review_by_customer_state,
    x="customer_state",
    y="total_reviews"
)

# Query 30: Overall Business Performance Summary

st.header("Overall Business Performance Summary")

business_performance = pd.read_sql(
    OVERALL_BUSINESS_PERFORMANCE_QUERY,
    engine
)

st.dataframe(business_performance, width="stretch")