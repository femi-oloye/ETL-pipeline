import pandas as pd
def extract_products_csv(path: str)->pd.DataFrame:
    try:
        df = pd.read_csv(path)
        print(f"🍔Loaded {len(df)} records from CSV")
        return df
    except Exception as e:
        print(f"😂😂😂😂😂😂😂😂😂: {e}")
        return pd.DataFrame()