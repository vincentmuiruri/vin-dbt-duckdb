"""Copy the raw CSV exports into the warehouse, unchanged: schema raw"""

import duckdb

con = duckdb.connect("shopflow.duckdb")
con.sql("CREATE SCHEMA IF NOT EXISTS raw")
for table in ["customers", "orders","order_items","products","web_events"]:
    con.sql(f"""
    CREATE OR REPLACE TABLE raw.{table} AS 
    SELECT * FROM read_csv_auto('raw_data/{table}.csv')
    """)
    n = con.sql(f"SELECT COUNT(*) FROM raw.{table}").fetchall()[0][0]
    print(f"raw.{table:<12} {n:>6} rows")
con.close()