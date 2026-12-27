import numpy as np
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"

RAW_DIR.mkdir(parents=True, exist_ok=True)

def generate_data():
    rng = np.random.default_rng(42)

    n = 100000

    customer_ids = rng.integers(1000, 10000, size=n)

    data = {
        "transaction_id": np.arange(1, n + 1),

        "customer_id": customer_ids,

        "product_id": rng.integers(100, 1000, size=n),

        "transaction_date": rng.choice(
            pd.date_range("2025-01-01", "2025-12-31"),
            size=n
        ),

        "quantity": rng.integers(1, 11, size=n),

        "unit_price": np.round(
            rng.uniform(100, 10000, size=n), 2
        ),

        "discount": rng.choice(
            [0, 5, 10, 15, 20, 25],
            size=n
        ),

        "payment_method": rng.choice(
            ["UPI", "Cash", "Credit Card", "Debit Card"],
            size=n
        ),

        "city": rng.choice(
            ["Bhopal", "Indore", "Delhi", "Mumbai",
             "Pune", "Bangalore", "Hyderabad"],
            size=n
        ),

        "order_status": rng.choice(
            ["Completed", "Cancelled", "Pending", "Returned"],
            size=n,
            p=[0.75, 0.10, 0.10, 0.05]
        ),

        "customer_email": [
            f"customer{i}@example.com"
            for i in customer_ids
        ]
    }

    df = pd.DataFrame(data)

    # Calculate transaction amount
    df["total_amount"] = (
        df["quantity"]
        * df["unit_price"]
        * (1 - df["discount"] / 100)
    ).round(2)

    # Introduce missing values
    df.loc[
        rng.choice(n, 1500, replace=False),
        "customer_email"
    ] = None

    df.loc[
        rng.choice(n, 1000, replace=False),
        "city"
    ] = None

    df.loc[
        rng.choice(n, 500, replace=False),
        "unit_price"
    ] = np.nan

    # Negative quantities
    df.loc[
        rng.choice(n, 400, replace=False),
        "quantity"
    ] = -5

    # Invalid discounts
    df.loc[
        rng.choice(n, 300, replace=False),
        "discount"
    ] = 150

    # Invalid emails
    df.loc[
        rng.choice(n, 500, replace=False),
        "customer_email"
    ] = "invalid_email"

    # Extreme prices
    df.loc[
        rng.choice(n, 200, replace=False),
        "unit_price"
    ] = 999999

    # Future transaction dates
    df.loc[
        rng.choice(n, 200, replace=False),
        "transaction_date"
    ] = pd.Timestamp("2099-01-01")

    # Incorrect transaction amounts
    df.loc[
        rng.choice(n, 300, replace=False),
        "total_amount"
    ] = -100

    # Introduce duplicate records
    duplicates = df.sample(
        n=1000,
        random_state=42
    )

    df = pd.concat(
        [df, duplicates],
        ignore_index=True
    )

    # Shuffle records
    df = df.sample(
        frac=1,
        random_state=42
    ).reset_index(drop=True)

    file_path = RAW_DIR / "transactions.csv"

    df.to_csv(file_path, index=False)

    print("Dataset generated successfully")
    print("Total records:", len(df))
    print("Total columns:", df.shape[1])
    print("Location:", file_path)

if __name__ == "__main__":
    generate_data()
