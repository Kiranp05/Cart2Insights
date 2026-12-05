import pandas as pd
from database import engine
# ==========================================
# CART2INSIGHTS - SQL BUSINESS ANALYSIS
# ==========================================

# ==========================================
# 1. SALES PERFORMANCE ANALYSIS
# ==========================================

# Query 1: Overall Sales KPIs

SALES_OVERVIEW_QUERY = """
SELECT
    COUNT(order_id) AS total_orders,
    SUM(order_status_delivered) AS delivered_orders,
    SUM(order_status_canceled) AS canceled_orders,
    SUM(total_order_value) AS total_revenue,
    AVG(total_order_value) AS average_order_value
FROM orders;
"""


# Query 2: Monthly Sales Performance

MONTHLY_SALES_QUERY = """
SELECT
    DATE_FORMAT(order_purchase_date, '%%Y-%%m') AS sales_month,
    COUNT(order_id) AS total_orders,
    SUM(total_order_value) AS monthly_revenue,
    AVG(total_order_value) AS average_order_value
FROM orders
GROUP BY DATE_FORMAT(order_purchase_date, '%%Y-%%m')
ORDER BY sales_month;
"""


# Query 3: Sales by Order Status

SALES_BY_STATUS_QUERY = """
SELECT
    CASE
        WHEN order_status_delivered = 1 THEN 'Delivered'
        WHEN order_status_canceled = 1 THEN 'Canceled'
        ELSE 'Other'
    END AS order_status,
    COUNT(order_id) AS total_orders,
    SUM(total_order_value) AS total_order_value,
    AVG(total_order_value) AS average_order_value
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC;
"""



# ==========================================
# QUERY 4: TOP PRODUCT CATEGORIES
# ==========================================

# Identify one-hot encoded product category columns

product_columns = pd.read_sql(
    "SHOW COLUMNS FROM products", engine
)

category_columns = [
    col for col in product_columns["Field"]
    if col.startswith("product_cat_")
]

# Reconstruct product category names

category_case = "CASE " + " ".join(
    f"WHEN p.`{col}` = 1 THEN '{col.replace('product_cat_', '').replace('_', ' ')}'"
    for col in category_columns
) + " ELSE 'Unknown' END"

TOP_CATEGORIES_QUERY = f"""
SELECT
    product_category,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(price) AS total_revenue,
    ROUND(AVG(price), 2) AS average_price
FROM (
    SELECT
        oi.order_id,
        oi.price,
        {category_case} AS product_category
    FROM order_items oi
    JOIN products p
        ON oi.product_id = p.product_id
) AS category_data
GROUP BY product_category
ORDER BY total_revenue DESC
LIMIT 10;
"""


# Query 5: Top 10 Best-Selling Products

TOP_PRODUCTS_QUERY = """
SELECT
    oi.product_id,
    COUNT(oi.order_item_id) AS units_sold,
    COUNT(DISTINCT oi.order_id) AS total_orders,
    SUM(oi.price) AS total_revenue,
    AVG(oi.price) AS average_price
FROM order_items oi
GROUP BY oi.product_id
ORDER BY units_sold DESC
LIMIT 10;
"""


# Query 6: Top 10 Highest-Revenue Products

TOP_REVENUE_PRODUCTS_QUERY = """
SELECT
    oi.product_id,
    COUNT(*) AS units_sold,
    COUNT(DISTINCT oi.order_id) AS total_orders,
    ROUND(SUM(oi.price), 2) AS total_revenue,
    ROUND(AVG(oi.price), 2) AS average_price
FROM order_items oi
GROUP BY oi.product_id
ORDER BY total_revenue DESC
LIMIT 10;
"""


# Query 7: Top 10 Customers by Spending

TOP_CUSTOMERS_QUERY = """
SELECT
    customer_id,
    COUNT(order_id) AS total_orders,
    ROUND(SUM(total_order_value), 2) AS total_spending,
    ROUND(AVG(total_order_value), 2) AS average_order_value
FROM orders
GROUP BY customer_id
ORDER BY total_spending DESC
LIMIT 10;
"""


# ==========================================
# 2. CUSTOMER ANALYSIS
# ==========================================

# Query 8: Repeat vs New Customers

REPEAT_CUSTOMERS_QUERY = """
WITH customer_orders AS (
    SELECT
        c.customer_unique_id,
        COUNT(o.order_id) AS total_orders
    FROM customers c
    JOIN orders o
        ON c.customer_id = o.customer_id
    GROUP BY c.customer_unique_id
)
SELECT
    CASE
        WHEN total_orders = 1 THEN 'New Customer'
        ELSE 'Repeat Customer'
    END AS customer_type,
    COUNT(*) AS total_customers
FROM customer_orders
GROUP BY customer_type
ORDER BY total_customers DESC;
"""


# Query 9: Customer Distribution by State

CUSTOMER_STATE_QUERY = """
SELECT
    CASE
        WHEN customer_state_AC = 1 THEN 'AC'
        WHEN customer_state_AL = 1 THEN 'AL'
        WHEN customer_state_AM = 1 THEN 'AM'
        WHEN customer_state_AP = 1 THEN 'AP'
        WHEN customer_state_BA = 1 THEN 'BA'
        WHEN customer_state_CE = 1 THEN 'CE'
        WHEN customer_state_DF = 1 THEN 'DF'
        WHEN customer_state_ES = 1 THEN 'ES'
        WHEN customer_state_GO = 1 THEN 'GO'
        WHEN customer_state_MA = 1 THEN 'MA'
        WHEN customer_state_MG = 1 THEN 'MG'
        WHEN customer_state_MS = 1 THEN 'MS'
        WHEN customer_state_MT = 1 THEN 'MT'
        WHEN customer_state_PA = 1 THEN 'PA'
        WHEN customer_state_PB = 1 THEN 'PB'
        WHEN customer_state_PE = 1 THEN 'PE'
        WHEN customer_state_PI = 1 THEN 'PI'
        WHEN customer_state_PR = 1 THEN 'PR'
        WHEN customer_state_RJ = 1 THEN 'RJ'
        WHEN customer_state_RN = 1 THEN 'RN'
        WHEN customer_state_RO = 1 THEN 'RO'
        WHEN customer_state_RR = 1 THEN 'RR'
        WHEN customer_state_RS = 1 THEN 'RS'
        WHEN customer_state_SC = 1 THEN 'SC'
        WHEN customer_state_SE = 1 THEN 'SE'
        WHEN customer_state_SP = 1 THEN 'SP'
        WHEN customer_state_TO = 1 THEN 'TO'
        ELSE 'Unknown'
    END AS customer_state,
    COUNT(DISTINCT customer_unique_id) AS total_customers
FROM customers
GROUP BY customer_state
ORDER BY total_customers DESC;
"""


# Query 10: Customer Distribution by State (Percentage)

CUSTOMER_STATE_PERCENTAGE_QUERY = """
WITH customer_state_data AS (
    SELECT
        customer_unique_id,
        CASE
            WHEN customer_state_AC = 1 THEN 'AC'
            WHEN customer_state_AL = 1 THEN 'AL'
            WHEN customer_state_AM = 1 THEN 'AM'
            WHEN customer_state_AP = 1 THEN 'AP'
            WHEN customer_state_BA = 1 THEN 'BA'
            WHEN customer_state_CE = 1 THEN 'CE'
            WHEN customer_state_DF = 1 THEN 'DF'
            WHEN customer_state_ES = 1 THEN 'ES'
            WHEN customer_state_GO = 1 THEN 'GO'
            WHEN customer_state_MA = 1 THEN 'MA'
            WHEN customer_state_MG = 1 THEN 'MG'
            WHEN customer_state_MS = 1 THEN 'MS'
            WHEN customer_state_MT = 1 THEN 'MT'
            WHEN customer_state_PA = 1 THEN 'PA'
            WHEN customer_state_PB = 1 THEN 'PB'
            WHEN customer_state_PE = 1 THEN 'PE'
            WHEN customer_state_PI = 1 THEN 'PI'
            WHEN customer_state_PR = 1 THEN 'PR'
            WHEN customer_state_RJ = 1 THEN 'RJ'
            WHEN customer_state_RN = 1 THEN 'RN'
            WHEN customer_state_RO = 1 THEN 'RO'
            WHEN customer_state_RR = 1 THEN 'RR'
            WHEN customer_state_RS = 1 THEN 'RS'
            WHEN customer_state_SC = 1 THEN 'SC'
            WHEN customer_state_SE = 1 THEN 'SE'
            WHEN customer_state_SP = 1 THEN 'SP'
            WHEN customer_state_TO = 1 THEN 'TO'
            ELSE 'Unknown'
        END AS customer_state
    FROM customers
)

SELECT
    customer_state,
    COUNT(DISTINCT customer_unique_id) AS total_customers,
    ROUND(
        COUNT(DISTINCT customer_unique_id) * 100.0 /
        SUM(COUNT(DISTINCT customer_unique_id)) OVER (),
        2
    ) AS customer_percentage
FROM customer_state_data
GROUP BY customer_state
ORDER BY total_customers DESC;
"""


# Query 11: Seller Distribution by State

SELLER_STATE_QUERY = """
SELECT
    CASE
        WHEN seller_state_AC = 1 THEN 'AC'
        WHEN seller_state_AM = 1 THEN 'AM'
        WHEN seller_state_BA = 1 THEN 'BA'
        WHEN seller_state_CE = 1 THEN 'CE'
        WHEN seller_state_DF = 1 THEN 'DF'
        WHEN seller_state_ES = 1 THEN 'ES'
        WHEN seller_state_GO = 1 THEN 'GO'
        WHEN seller_state_MA = 1 THEN 'MA'
        WHEN seller_state_MG = 1 THEN 'MG'
        WHEN seller_state_MS = 1 THEN 'MS'
        WHEN seller_state_MT = 1 THEN 'MT'
        WHEN seller_state_PA = 1 THEN 'PA'
        WHEN seller_state_PB = 1 THEN 'PB'
        WHEN seller_state_PE = 1 THEN 'PE'
        WHEN seller_state_PI = 1 THEN 'PI'
        WHEN seller_state_PR = 1 THEN 'PR'
        WHEN seller_state_RJ = 1 THEN 'RJ'
        WHEN seller_state_RN = 1 THEN 'RN'
        WHEN seller_state_RO = 1 THEN 'RO'
        WHEN seller_state_RS = 1 THEN 'RS'
        WHEN seller_state_SC = 1 THEN 'SC'
        WHEN seller_state_SE = 1 THEN 'SE'
        WHEN seller_state_SP = 1 THEN 'SP'
        ELSE 'Unknown'
    END AS seller_state,

    COUNT(DISTINCT seller_id) AS total_sellers

FROM sellers

GROUP BY seller_state

ORDER BY total_sellers DESC;
"""


# Query 12: Top 10 Sellers by Revenue

TOP_SELLERS_REVENUE_QUERY = """
SELECT
    oi.seller_id,
    COUNT(DISTINCT oi.order_id) AS total_orders,
    COUNT(oi.order_item_id) AS units_sold,
    ROUND(SUM(oi.price), 2) AS total_revenue,
    ROUND(AVG(oi.price), 2) AS average_price

FROM order_items oi

JOIN sellers s
    ON oi.seller_id = s.seller_id

GROUP BY oi.seller_id

ORDER BY total_revenue DESC

LIMIT 10;
"""


# Query 13: Top 10 Sellers by Number of Orders

TOP_SELLERS_BY_ORDERS_QUERY = """
SELECT
    oi.seller_id,

    COUNT(DISTINCT oi.order_id) AS total_orders,

    COUNT(oi.order_item_id) AS units_sold,

    ROUND(SUM(oi.price), 2) AS total_revenue

FROM order_items oi

GROUP BY oi.seller_id

ORDER BY total_orders DESC

LIMIT 10;
"""


# Query 14: Seller Performance Analysis

SELLER_PERFORMANCE_QUERY = """
SELECT
    oi.seller_id,

    COUNT(DISTINCT oi.order_id) AS total_orders,

    COUNT(oi.order_item_id) AS units_sold,

    ROUND(SUM(oi.price), 2) AS total_revenue,

    ROUND(AVG(oi.price), 2) AS average_item_price,

    ROUND(
        SUM(oi.price) / COUNT(DISTINCT oi.order_id),
        2
    ) AS average_revenue_per_order,

    RANK() OVER (
        ORDER BY SUM(oi.price) DESC
    ) AS revenue_rank

FROM order_items oi

GROUP BY oi.seller_id

ORDER BY total_revenue DESC;
"""


# Query 15: Overall Delivery Performance

DELIVERY_OVERVIEW_QUERY = """
SELECT

    COUNT(order_id) AS total_orders,

    SUM(
        CASE
            WHEN order_delivered_customer_date IS NOT NULL
            THEN 1 ELSE 0
        END
    ) AS delivered_orders,

    SUM(
        CASE
            WHEN order_delivered_customer_date IS NULL
            THEN 1 ELSE 0
        END
    ) AS not_delivered_orders,

    ROUND(
        AVG(delivery_days), 2
    ) AS average_delivery_days,

    SUM(
        CASE
            WHEN delivery_delay > 0
            THEN 1 ELSE 0
        END
    ) AS delayed_orders,

    SUM(
        CASE
            WHEN delivery_delay <= 0
                 AND order_delivered_customer_date IS NOT NULL
            THEN 1 ELSE 0
        END
    ) AS on_time_or_early_orders

FROM orders;
"""

# Query 16: Delivery Status Distribution

DELIVERY_STATUS_QUERY = """
SELECT
    CASE
        WHEN order_status_delivered = 1 THEN 'Delivered'
        WHEN order_status_canceled = 1 THEN 'Canceled'
        ELSE 'Not Delivered'
    END AS delivery_status,
    COUNT(order_id) AS total_orders
FROM orders
GROUP BY delivery_status
ORDER BY total_orders DESC;
"""


# Query 17: Overall Delivery Performance Analysis
DELIVERY_PERFORMANCE_QUERY = """
SELECT
    COUNT(*) AS total_orders,
    SUM(order_status_delivered) AS delivered_orders,
    ROUND(AVG(delivery_days), 2) AS average_delivery_days,
    ROUND(AVG(delivery_delay), 2) AS average_delivery_delay,
    SUM(CASE
        WHEN delivery_delay <= 0 THEN 1
        ELSE 0
    END) AS on_time_orders,
    SUM(CASE
        WHEN delivery_delay > 0 THEN 1
        ELSE 0
    END) AS late_orders
FROM orders
WHERE order_status_delivered = 1;
"""



# Query 18: Delivery Status Distribution
DELIVERY_STATUS_QUERY = """
SELECT
    CASE
        WHEN delivery_delay <= 0 THEN 'On Time'
        WHEN delivery_delay > 0 THEN 'Late'
    END AS delivery_status,
    COUNT(*) AS total_orders,
    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(),
        2
    ) AS percentage
FROM orders
WHERE order_status_delivered = 1
GROUP BY delivery_status
ORDER BY total_orders DESC;
"""


# Query 19: Average Delivery Time by Product Category
CATEGORY_DELIVERY_TIME_QUERY = """
SELECT
    COALESCE(
        pct.product_category_name_english,
        'Unknown'
    ) AS product_category,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(AVG(o.delivery_days), 2) AS average_delivery_days
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
JOIN products p
    ON oi.product_id = p.product_id
LEFT JOIN product_category_translation pct
    ON p.product_category_name = pct.product_category_name
WHERE o.order_status_delivered = 1
GROUP BY product_category
ORDER BY average_delivery_days DESC
LIMIT 10;
"""


# Query 20: Top 10 Product Categories by Number of Orders

TOP_CATEGORIES_BY_ORDERS_QUERY = """
SELECT
    product_category,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(*) AS total_items
FROM (
    SELECT
        oi.order_id,
        oi.order_item_id,
        CASE
            WHEN p.product_cat_agro_industria_e_comercio = 1 THEN 'Agro Industria'
            WHEN p.product_cat_alimentos = 1 THEN 'Alimentos'
            WHEN p.product_cat_alimentos_bebidas = 1 THEN 'Alimentos Bebidas'
            WHEN p.product_cat_audio = 1 THEN 'Audio'
            WHEN p.product_cat_automotivo = 1 THEN 'Automotivo'
            WHEN p.product_cat_bebes = 1 THEN 'Bebes'
            WHEN p.product_cat_bebidas = 1 THEN 'Bebidas'
            WHEN p.product_cat_beleza_saude = 1 THEN 'Beleza Saude'
            WHEN p.product_cat_brinquedos = 1 THEN 'Brinquedos'
            WHEN p.product_cat_cama_mesa_banho = 1 THEN 'Cama Mesa Banho'
            WHEN p.product_cat_casa_conforto = 1 THEN 'Casa Conforto'
            WHEN p.product_cat_cool_stuff = 1 THEN 'Cool Stuff'
            WHEN p.product_cat_esporte_lazer = 1 THEN 'Esporte Lazer'
            WHEN p.product_cat_informatica_acessorios = 1 THEN 'Informatica Acessorios'
            WHEN p.product_cat_moveis_decoracao = 1 THEN 'Moveis Decoracao'
            WHEN p.product_cat_papelaria = 1 THEN 'Papelaria'
            WHEN p.product_cat_pet_shop = 1 THEN 'Pet Shop'
            WHEN p.product_cat_relogios_presentes = 1 THEN 'Relogios Presentes'
            WHEN p.product_cat_telefonia = 1 THEN 'Telefonia'
            WHEN p.product_cat_utilidades_domesticas = 1 THEN 'Utilidades Domesticas'
            ELSE 'Other'
        END AS product_category
    FROM order_items oi
    JOIN products p
        ON oi.product_id = p.product_id
) AS category_orders
GROUP BY product_category
ORDER BY total_orders DESC
LIMIT 10;
"""


# Query 21: Customer Review Score Distribution

REVIEW_SCORE_DISTRIBUTION_QUERY = """
SELECT
    review_score,
    COUNT(*) AS total_reviews,
    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(),
        2
    ) AS review_percentage
FROM order_reviews
GROUP BY review_score
ORDER BY review_score;
"""


# Query 22: Average Review Score by Product Category

CATEGORY_REVIEW_SCORE_QUERY = """
SELECT
    product_category,
    COUNT(*) AS total_reviews,
    ROUND(AVG(review_score), 2) AS average_review_score
FROM (
    SELECT
        r.review_score,
        CASE
            WHEN p.product_cat_agro_industria_e_comercio = 1 THEN 'Agro Industria'
            WHEN p.product_cat_alimentos = 1 THEN 'Alimentos'
            WHEN p.product_cat_alimentos_bebidas = 1 THEN 'Alimentos Bebidas'
            WHEN p.product_cat_audio = 1 THEN 'Audio'
            WHEN p.product_cat_automotivo = 1 THEN 'Automotivo'
            WHEN p.product_cat_bebes = 1 THEN 'Bebes'
            WHEN p.product_cat_bebidas = 1 THEN 'Bebidas'
            WHEN p.product_cat_beleza_saude = 1 THEN 'Beleza Saude'
            WHEN p.product_cat_brinquedos = 1 THEN 'Brinquedos'
            WHEN p.product_cat_cama_mesa_banho = 1 THEN 'Cama Mesa Banho'
            WHEN p.product_cat_casa_conforto = 1 THEN 'Casa Conforto'
            WHEN p.product_cat_cool_stuff = 1 THEN 'Cool Stuff'
            WHEN p.product_cat_esporte_lazer = 1 THEN 'Esporte Lazer'
            WHEN p.product_cat_informatica_acessorios = 1 THEN 'Informatica Acessorios'
            WHEN p.product_cat_moveis_decoracao = 1 THEN 'Moveis Decoracao'
            WHEN p.product_cat_papelaria = 1 THEN 'Papelaria'
            WHEN p.product_cat_pet_shop = 1 THEN 'Pet Shop'
            WHEN p.product_cat_relogios_presentes = 1 THEN 'Relogios Presentes'
            WHEN p.product_cat_telefonia = 1 THEN 'Telefonia'
            WHEN p.product_cat_utilidades_domesticas = 1 THEN 'Utilidades Domesticas'
            ELSE 'Other'
        END AS product_category
    FROM order_reviews r
    JOIN orders o
        ON r.order_id = o.order_id
    JOIN order_items oi
        ON o.order_id = oi.order_id
    JOIN products p
        ON oi.product_id = p.product_id
) AS category_reviews
GROUP BY product_category
ORDER BY average_review_score DESC;
"""



# Query 23: Monthly Customer Review Trends

MONTHLY_REVIEW_TRENDS_QUERY = """
SELECT
    DATE_FORMAT(o.order_purchase_date, '%%Y-%%m') AS review_month,
    COUNT(*) AS total_reviews,
    ROUND(AVG(r.review_score), 2) AS average_review_score
FROM order_reviews r
JOIN orders o
    ON r.order_id = o.order_id
GROUP BY review_month
ORDER BY review_month;
"""


# Query 24: Review Score by Order Status

REVIEW_BY_ORDER_STATUS_QUERY = """
SELECT
    CASE
        WHEN o.order_status_delivered = 1 THEN 'Delivered'
        WHEN o.order_status_canceled = 1 THEN 'Canceled'
        ELSE 'Other'
    END AS order_status,
    COUNT(*) AS total_reviews,
    ROUND(AVG(r.review_score), 2) AS average_review_score,
    SUM(CASE WHEN r.review_score = 5 THEN 1 ELSE 0 END) AS five_star_reviews,
    SUM(CASE WHEN r.review_score <= 2 THEN 1 ELSE 0 END) AS low_score_reviews
FROM order_reviews r
JOIN orders o
    ON r.order_id = o.order_id
GROUP BY order_status
ORDER BY average_review_score DESC;
"""



# Query 25: Review Score Distribution by Customer State

REVIEW_BY_STATE_QUERY = """
SELECT
    c.customer_state,
    COUNT(*) AS total_reviews,
    ROUND(AVG(r.review_score), 2) AS average_review_score,
    SUM(CASE WHEN r.review_score = 5 THEN 1 ELSE 0 END) AS five_star_reviews,
    SUM(CASE WHEN r.review_score <= 2 THEN 1 ELSE 0 END) AS low_score_reviews
FROM order_reviews r
JOIN orders o
    ON r.order_id = o.order_id
JOIN customers c
    ON o.customer_id = c.customer_id
GROUP BY c.customer_state
ORDER BY average_review_score DESC;
"""



# Query 26: Review Score by Payment Type

REVIEW_BY_PAYMENT_QUERY = """
SELECT
    payment_type,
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
        CASE
            WHEN p.payment_type_boleto = 1 THEN 'Boleto'
            WHEN p.payment_type_credit_card = 1 THEN 'Credit Card'
            WHEN p.payment_type_debit_card = 1 THEN 'Debit Card'
            WHEN p.payment_type_voucher = 1 THEN 'Voucher'
            WHEN p.payment_type_not_defined = 1 THEN 'Not Defined'
            ELSE 'Unknown'
        END AS payment_type

    FROM order_reviews r

    INNER JOIN (
        SELECT
            order_id,
            MAX(payment_type_boleto) AS payment_type_boleto,
            MAX(payment_type_credit_card) AS payment_type_credit_card,
            MAX(payment_type_debit_card) AS payment_type_debit_card,
            MAX(payment_type_voucher) AS payment_type_voucher,
            MAX(payment_type_not_defined) AS payment_type_not_defined
        FROM order_payments
        GROUP BY order_id
    ) p
        ON r.order_id = p.order_id

) AS review_payment_data

GROUP BY payment_type

ORDER BY average_review_score DESC;
"""


# Query 27: Delivery Delay vs Review Score

REVIEW_BY_DELIVERY_DELAY_QUERY = """
SELECT
    CASE
        WHEN o.delivery_delay < 0 THEN 'Early Delivery'
        WHEN o.delivery_delay = 0 THEN 'On-Time Delivery'
        WHEN o.delivery_delay > 0 THEN 'Late Delivery'
        ELSE 'Unknown'
    END AS delivery_category,

    COUNT(DISTINCT r.review_id) AS total_reviews,

    ROUND(AVG(r.review_score), 2) AS average_review_score,

    SUM(CASE
        WHEN r.review_score = 5 THEN 1
        ELSE 0
    END) AS five_star_reviews,

    SUM(CASE
        WHEN r.review_score <= 2 THEN 1
        ELSE 0
    END) AS low_score_reviews

FROM order_reviews r

JOIN orders o
    ON r.order_id = o.order_id

GROUP BY delivery_category

ORDER BY average_review_score DESC;
"""



# Query 28: Five-Star and Low-Score Reviews by Product Category

REVIEW_CATEGORY_SATISFACTION_QUERY = """
SELECT
    product_category,

    COUNT(DISTINCT review_id) AS total_reviews,

    ROUND(AVG(review_score), 2) AS average_review_score,

    SUM(CASE
        WHEN review_score = 5 THEN 1
        ELSE 0
    END) AS five_star_reviews,

    SUM(CASE
        WHEN review_score <= 2 THEN 1
        ELSE 0
    END) AS low_score_reviews,

    ROUND(
        SUM(CASE WHEN review_score = 5 THEN 1 ELSE 0 END)
        * 100.0 / COUNT(DISTINCT review_id), 2
    ) AS five_star_percentage,

    ROUND(
        SUM(CASE WHEN review_score <= 2 THEN 1 ELSE 0 END)
        * 100.0 / COUNT(DISTINCT review_id), 2
    ) AS low_score_percentage

FROM (
    SELECT
        r.review_id,
        r.review_score,
        CASE
            WHEN p.product_cat_agro_industria_e_comercio = 1
                THEN 'agro industria e comercio'
            WHEN p.product_cat_alimentos = 1
                THEN 'alimentos'
            WHEN p.product_cat_alimentos_bebidas = 1
                THEN 'alimentos bebidas'
            WHEN p.product_cat_automotivo = 1
                THEN 'automotivo'
            WHEN p.product_cat_bebes = 1
                THEN 'bebes'
            ELSE 'Other'
        END AS product_category

    FROM order_reviews r

    JOIN order_items oi
        ON r.order_id = oi.order_id

    JOIN products p
        ON oi.product_id = p.product_id

) AS category_reviews

GROUP BY product_category

ORDER BY average_review_score DESC;
"""


OVERALL_BUSINESS_PERFORMANCE_QUERY = """
WITH order_metrics AS (
    SELECT
        COUNT(*) AS total_orders,
        SUM(total_order_value) AS total_revenue,
        AVG(total_order_value) AS average_order_value,
        SUM(CASE WHEN order_status_delivered = 1 THEN 1 ELSE 0 END)
            AS delivered_orders,
        SUM(CASE WHEN order_status_canceled = 1 THEN 1 ELSE 0 END)
            AS canceled_orders
    FROM orders
),

customer_metrics AS (
    SELECT
        COUNT(DISTINCT customer_unique_id) AS total_customers
    FROM customers
),

product_metrics AS (
    SELECT
        COUNT(*) AS total_products
    FROM products
),

seller_metrics AS (
    SELECT
        COUNT(*) AS total_sellers
    FROM sellers
),

review_metrics AS (
    SELECT
        COUNT(*) AS total_reviews,
        ROUND(AVG(review_score), 2) AS average_review_score
    FROM order_reviews
)

SELECT
    o.total_orders,
    o.total_revenue,
    ROUND(o.average_order_value, 2) AS average_order_value,
    o.delivered_orders,
    o.canceled_orders,
    c.total_customers,
    p.total_products,
    s.total_sellers,
    r.total_reviews,
    r.average_review_score

FROM order_metrics o
CROSS JOIN customer_metrics c
CROSS JOIN product_metrics p
CROSS JOIN seller_metrics s
CROSS JOIN review_metrics r;
"""


# ==========================================
# 3. STANDALONE QUERY TESTING
# ==========================================

# This block executes ONLY when queries.py
# is run directly, not when imported by app.py.

if __name__ == "__main__":

    import pandas as pd
    from database import engine

    # Query 1
    df = pd.read_sql(SALES_OVERVIEW_QUERY, engine)

    print("\nSALES PERFORMANCE OVERVIEW")
    print(df.to_string(index=False))

    # Query 2
    monthly_sales = pd.read_sql(MONTHLY_SALES_QUERY, engine)

    print("\nMONTHLY SALES PERFORMANCE")
    print(monthly_sales.to_string(index=False))

    # Query 3
    sales_by_status = pd.read_sql(SALES_BY_STATUS_QUERY, engine)

    print("\nSALES BY ORDER STATUS")
    print(sales_by_status.to_string(index=False))

    # Products table structure
    print("\nPRODUCTS TABLE STRUCTURE")
    products_structure = pd.read_sql("DESCRIBE products", engine)
    print(products_structure.to_string(index=False))
    

    # Query 5
    top_products = pd.read_sql(TOP_PRODUCTS_QUERY, engine)

    print("\nTOP 10 BEST-SELLING PRODUCTS")
    print(top_products.to_string(index=False))

    # Query 6
    top_revenue_products = pd.read_sql(
        TOP_REVENUE_PRODUCTS_QUERY, engine
    )

    print("\nTOP 10 HIGHEST-REVENUE PRODUCTS")
    print(top_revenue_products.to_string(index=False))

    # Query 7
    top_customers = pd.read_sql(TOP_CUSTOMERS_QUERY, engine)

    print("\nTOP 10 CUSTOMERS BY SPENDING")
    print(top_customers.to_string(index=False))

    # Query 8
    repeat_customers = pd.read_sql(
        REPEAT_CUSTOMERS_QUERY, engine
    )

    print("\nREPEAT VS NEW CUSTOMERS")
    print(repeat_customers.to_string(index=False))

    # Customers table structure
    print("\nCUSTOMERS TABLE STRUCTURE")
    print(pd.read_sql("DESCRIBE customers", engine).to_string(index=False))

    # Geolocation table structure
    print("\nGEOLOCATION TABLE STRUCTURE")
    print(pd.read_sql("DESCRIBE geolocation", engine).to_string(index=False))

    # Query 9
    customer_state = pd.read_sql(CUSTOMER_STATE_QUERY, engine)

    print("\nCUSTOMER DISTRIBUTION BY STATE")
    print(customer_state.to_string(index=False))

    # Query 10
    customer_state_percentage = pd.read_sql(
        CUSTOMER_STATE_PERCENTAGE_QUERY, engine
    )

    print("\nCUSTOMER DISTRIBUTION BY STATE (PERCENTAGE)")
    print(customer_state_percentage.to_string(index=False))
