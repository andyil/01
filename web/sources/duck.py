# /// script
# dependencies = [
#   "duckdb"
# ]
# ///


import duckdb
import sys


query = f"SELECT * FROM read_csv('{sys.argv[1]}');"

duckdb.sql(query).show()

