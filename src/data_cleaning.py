import pandas as pd

input_path = "data/raw/2019-Oct.csv"
output_path = "data/processed/cleaned_events.csv"

chunk_size = 500000

total_rows = 0
total_zero_prices = 0
total_negative_prices = 0
first_chunk = True

for df in pd.read_csv(input_path, chunksize=chunk_size):

    # Convert timestamp
    df["event_time"] = pd.to_datetime(
        df["event_time"], utc=True
    )

    # Handle missing values
    df["category_code"] = df["category_code"].fillna("unknown")
    df["brand"] = df["brand"].fillna("unknown")

    # Track price anomalies
    total_zero_prices += (df["price"] == 0).sum()
    total_negative_prices += (df["price"] < 0).sum()

    # Track processed records
    total_rows += len(df)

    # Save cleaned data
    df.to_csv(
        output_path,
        mode="w" if first_chunk else "a",
        header=first_chunk,
        index=False
    )

    first_chunk = False

    print(f"Processed {total_rows:,} rows")

print("\nData cleaning completed")
print(f"Total records: {total_rows:,}")
print(f"Zero prices: {total_zero_prices:,}")
print(f"Negative prices: {total_negative_prices:,}")