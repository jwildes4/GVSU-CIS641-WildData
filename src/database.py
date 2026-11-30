import os
import psycopg
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path(__file__).resolve().parent.parent / ".env")


# Establish PostgreSQL database connection
def get_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )


# Retrieve existing customer IDs to prevent duplicate records
def get_existing_customer_ids():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT customer_id FROM customers")
            return {row[0] for row in cur.fetchall()}


# Insert validated records into PostgreSQL using parameterized SQL
def import_customers(records):
    query = """
        INSERT INTO customers (
            customer_id,
            first_name,
            last_name,
            email,
            age
        )
        VALUES (
            %(customer_id)s,
            %(first_name)s,
            %(last_name)s,
            %(email)s,
            %(age)s
        )
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.executemany(query, records)

    return len(records)
