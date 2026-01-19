import time
import pandas as pd
import polars as pl
import duckdb
import dask.dataframe as dd
import pyarrow.csv as pv
import pyarrow as pa

# --- CONFIG ---
DATA_FILE = "data/taxi_trips.csv"  # <-- replace with your CSV path
results = []

# --- HELPER FUNCTION ---
def benchmark(func, name):
    try:
        print(f"Starting {name} ingestion...")
        start = time.time()
        df = func()
        elapsed = time.time() - start
        print(f"{name} done in {elapsed:.4f} seconds\n")
        return elapsed
    except Exception as e:
        print(f"{name} failed: {e}")
        return None

# --- INGESTION FUNCTIONS ---
def ingest_pandas():
    return pd.read_csv(DATA_FILE)

def ingest_polars():
    return pl.read_csv(DATA_FILE)

def ingest_duckdb():
    con = duckdb.connect()
    return con.execute(f"SELECT * FROM read_csv_auto('{DATA_FILE}')").df()

def ingest_dask():
    df = dd.read_csv(DATA_FILE, assume_missing=True)
    df.compute()  # force evaluation
    return df

def ingest_pyarrow():
    table = pv.read_csv(DATA_FILE)
    return table.to_pandas()

# --- RUN BENCHMARKS ---
results.append(("Pandas", benchmark(ingest_pandas, "Pandas")))
results.append(("Polars", benchmark(ingest_polars, "Polars")))
results.append(("DuckDB", benchmark(ingest_duckdb, "DuckDB")))
results.append(("Dask", benchmark(ingest_dask, "Dask")))
results.append(("PyArrow", benchmark(ingest_pyarrow, "PyArrow")))

# --- DISPLAY RESULTS ---
print("Ingestion Benchmark Results:")
for lib, t in results:
    print(f"{lib}: {t} seconds")

# --- SAVE RESULTS ---
results_df = pd.DataFrame(results, columns=["Library", "Time_seconds"])
results_df.to_csv("results.csv", index=False)
print("\nResults saved to results.csv")
