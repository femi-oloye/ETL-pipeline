# extract.py
import pandas as pd
import requests

def extract_sales_csv(path: str)->pd.DataFrame:
    return pd.read_csv(path)


