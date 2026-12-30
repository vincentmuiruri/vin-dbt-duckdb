import duckdb

con = duckdb.connect("shopflow.duckdb", read_only=True)
for table in ["customers", "orders", "order_items", "products", "web_events"]:
    print(f"\nraw.{table}")
    for row in con.sql(f"DESCRIBE raw.{table}").fetchall():
        print(f"    {row[0]:<20} {row[1]}")
con.close()