
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text, inspect
from sqlalchemy.engine import URL

# Load environment variables
load_dotenv()

# Database configuration
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME")

# Validate configuration
if not DB_USER or not DB_NAME:
    raise ValueError("Check DB_USER and DB_NAME in .env")

# Create database URL
DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)

# Create SQLAlchemy engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)


# Test database connection
def test_connection():

    try:
        with engine.connect() as connection:

            result = connection.execute(
                text("SELECT DATABASE(), VERSION()")
            )

            database, version = result.fetchone()

            print("MySQL connection successful!")
            print(f"Database: {database}")
            print(f"MySQL Version: {version}")

    except Exception as error:
        print("MySQL connection failed!")
        print(f"Error: {error}")


# Verify database tables
def get_table_names():

    try:
        inspector = inspect(engine)
        tables = inspector.get_table_names()

        print("\nAvailable MySQL Tables:")

        for table in tables:
            print(f"- {table}")

        print(f"\nTotal Tables: {len(tables)}")

        return tables

    except Exception as error:
        print(f"Table verification failed: {error}")
        return []
    
# Inspect all database table schemas
def inspect_table_schemas():

    inspector = inspect(engine)
    tables = inspector.get_table_names()

    for table in tables:

        print(f"\n{'=' * 60}")
        print(f"TABLE: {table}")
        print('=' * 60)

        columns = inspector.get_columns(table)

        for column in columns:
            print(
                f"{column['name']} "
                f"-> {column['type']}"
            )



# Main execution
if __name__ == "__main__":
    test_connection()
    get_table_names()
    inspect_table_schemas()
