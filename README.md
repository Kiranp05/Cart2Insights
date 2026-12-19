# Cart2Insights: Decoding E-Commerce Performance

Cart2Insights is an end-to-end e-commerce analytics project built with the Brazilian Olist public dataset. It combines data cleaning, exploratory and statistical analysis, MySQL storage, SQL-based business reporting, and a Streamlit dashboard to analyze sales, customers, products, sellers, delivery performance, payments, and customer reviews.

The project answers operational and strategic questions such as:

- What are the platform's revenue and order trends?
- Which products, categories, and sellers perform best?
- How does customer behavior differ between new and repeat customers?
- How efficient is order delivery?
- Do delayed deliveries lead to lower customer review scores?
- Which locations, payment types, and product categories have the strongest or weakest customer satisfaction?

## Project Status

The complete analysis workflow is implemented:

- Nine raw Olist CSV datasets profiled and cleaned
- Cleaned datasets exported under `data/cleaned/`
- Cleaned tables loaded into MySQL
- Engineered order, customer, product, and seller features
- EDA and statistical hypothesis testing completed
- 30 business SQL queries documented and implemented
- Streamlit dashboard verified against the MySQL database

## Key Results

Representative findings from the analysis include:

- **Sales:** 96,461 orders generated approximately 9.995 million in revenue, with an average order value of 103.61.
- **Customers:** 93,342 unique customers were identified. About 97% were new customers and only 2,800 were repeat customers.
- **Products:** *Cama Mesa Banho* generated the highest category revenue, while *Relogios Presentes* had the highest average price.
- **Sellers:** The highest-revenue seller and the highest-order-volume seller were different, showing that sales volume does not always correlate directly with revenue.
- **Delivery:** 89,922 orders were delivered on time and 6,533 were delayed. Average delivery time was 12.5 days.
- **Customer satisfaction:** 67.93% of reviews were five-star reviews and 22.61% were four-star reviews.
- **Statistical finding:** A Welch's independent-samples t-test found that delayed orders had significantly lower average review scores than on-time orders (4.15 versus 4.60, p < 0.001). A Mann-Whitney U test confirmed the result.

These findings establish an association between delivery delays and lower satisfaction, not proof that delay alone caused the difference.

## Repository Structure

```text
Cart2Insights/
|-- data/
|   |-- raw/                  # Original Olist CSV files
|   `-- cleaned/              # Cleaned and feature-engineered CSV files
|-- notebooks/
|   |-- 01_data_understanding.ipynb
|   |-- 02_data_quality_analysis.ipynb
|   |-- 03_data_cleaning.ipynb
|   |-- 04_sql_analysis.ipynb
|   |-- 05_feature_engineering.ipynb
|   |-- 06_eda.ipynb
|   `-- 07_statistical_analysis.ipynb
|-- reports/
|   |-- business_problem_and_dataset_understanding.md
|   `-- business_insights.md
|-- streamlit/
|   |-- app.py                # Streamlit dashboard
|   |-- database.py           # MySQL connection and schema inspection
|   |-- queries.py            # Reusable business SQL queries
|   `-- utils.py
|-- requirements.txt
`-- .env                     # Local database credentials; excluded by Git
```

`data/raw/` and `data/cleaned/` are ignored by Git. This keeps large datasets and locally generated data out of version control.

## Dataset

The project uses the nine Olist e-commerce datasets:

| Table | Purpose |
|---|---|
| `customers` | Customer IDs, ZIP prefixes, cities, and states |
| `orders` | Purchase, approval, delivery, status, and engineered order metrics |
| `order_items` | Items, products, sellers, prices, and freight values |
| `products` | Product attributes and one-hot encoded category indicators |
| `sellers` | Seller IDs, locations, and seller features |
| `order_payments` | Payment type, installments, and payment values |
| `order_reviews` | Review IDs, scores, comments, and dates |
| `product_category_translation` | Portuguese-to-English category mapping |
| `geolocation` | ZIP-prefix geographic coordinates and locations |

The raw data contains over 1.6 million rows across the nine files.

## Analysis Workflow

Run the notebooks in numerical order:

1. **Data understanding** - loads all CSV files, inspects schemas, and creates a data dictionary.
2. **Data quality** - identifies missing values, duplicate records, date types, and category inconsistencies.
3. **Data cleaning** - converts timestamps, handles missing values, creates one-hot category/state/payment columns, and exports cleaned CSV files.
4. **SQL analysis** - creates MySQL tables and loads the cleaned datasets.
5. **Feature engineering** - creates:
   - total_order_value
   - delivery_days
   - delivery_delay
   - customer order count and spending
   - average order value
   - seller revenue and order count
   - repeat-customer indicator
6. **EDA** - performs univariate, bivariate, multivariate, trend, distribution, outlier, and correlation analysis.
7. **Statistical analysis** - tests whether delivery delays are associated with lower review scores using Welch's t-test and Mann-Whitney U test.

## SQL and Dashboard Coverage

The dashboard is organized into product, customer, delivery, and customer-experience analysis.

It reports and visualizes:

- Overall and monthly sales
- Sales by order status
- Top categories and products
- Top customers and repeat customers
- Customer and seller distribution by state
- Seller revenue, order count, and performance
- Delivery status, timing, delay, and category-level delivery time
- Review-score distribution and monthly trends
- Reviews by order status, payment type, location, and delivery delay
- Category-level five-star and low-score percentages
- Overall business KPI summary

SQL logic is maintained in `streamlit/queries.py`. The dashboard runs the queries through SQLAlchemy and renders dataframes and charts with Streamlit and Pandas.

## Prerequisites

- Windows 10 or 11
- Python 3.11 or later
- MySQL 8.0 or later
- At least 2 GB of free disk space for datasets and the Python environment

The repository currently includes a local virtual environment named `venv/`; for reproducible setup, creating a new environment is recommended.

## Installation

### 1. Clone the repository

```powershell
git clone https://github.com/Kiranp05/Cart2Insights.git
cd Cart2Insights
```

### 2. Create and activate a virtual environment

```powershell
py -3.11 -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Configure MySQL

Create a database for the project:

```sql
CREATE DATABASE cart2insights_db;
```

Create a `.env` file in the project root:

```dotenv
DB_HOST=localhost
DB_PORT=3306
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=cart2insights_db
```

Never commit `.env` or database passwords. The repository `.gitignore` already excludes `.env`.

### 5. Add the raw datasets

Place the nine original Olist CSV files in `data/raw/`. Use the notebook workflow to produce cleaned CSV files in `data/cleaned/`.

The raw filenames required by the notebooks are:

```text
olist_customers_dataset.csv
olist_orders_dataset.csv
olist_order_items_dataset.csv
olist_products_dataset.csv
olist_sellers_dataset.csv
olist_order_payments_dataset.csv
olist_order_reviews_dataset.csv
product_category_name_translation.csv
olist_geolocation_dataset.csv
```

## Rebuilding the MySQL Database

Open the notebooks in VS Code or Jupyter and run them in this order:

```powershell
jupyter lab
```

Run these notebooks sequentially:

```text
01_data_understanding.ipynb
02_data_quality_analysis.ipynb
03_data_cleaning.ipynb
04_sql_analysis.ipynb
05_feature_engineering.ipynb
06_eda.ipynb
07_statistical_analysis.ipynb
```

Before rerunning data loading, the SQL notebook drops or truncates the project tables as needed. Verify the database connection and list the tables with:

```powershell
python streamlit/database.py
```

## Running the Streamlit Dashboard

From the project root:

```powershell
python -m streamlit run streamlit/app.py
```

The dashboard will open at:

```text
http://localhost:8501
```

The MySQL server must be running and the nine project tables must already exist.

## Running SQL Queries Without the Dashboard

The reusable query module contains a standalone test block:

```powershell
python streamlit/queries.py
```

This prints selected sales, product, customer, and table-schema results to the terminal.

## Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Plotly
- Jupyter Notebook
- MySQL
- SQLAlchemy and PyMySQL
- python-dotenv
- Streamlit
- SciPy and scikit-learn

## Reports

- [Business problem and dataset understanding](reports/business_problem_and_dataset_understanding.md)
- [Business insights](reports/business_insights.md)

## Limitations

- The data represents a historical Brazilian Olist marketplace snapshot rather than live commercial data.
- MySQL and Streamlit configuration is intended for local development.
- Several dashboard category mappings are reconstructed from one-hot encoded columns.
- Statistical findings describe associations in this dataset and do not prove causation.
- Large raw and cleaned datasets are excluded from Git and must be restored locally.

## Author

**Kiran P**

GitHub: [Kiranp05](https://github.com/Kiranp05)
