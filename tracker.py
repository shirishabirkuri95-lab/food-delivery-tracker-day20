import pandas as pd

def clean_data(df):
    # Input Check + Edge Case
    if df is None or df.empty:
        return df
    df = df.drop_duplicates()
    df['delivery_time_mins'] = pd.to_numeric(df['delivery_time_mins'], errors='coerce')
    df = df.dropna(subset=['delivery_time_mins'])
    df['order_amount'] = df['order_amount'].fillna(0)
    return df

def get_late_orders(df):
    return df[df['delivery_time_mins'] > 45]

def get_summary(df):
    df = clean_data(df)
    return {
        "total": int(len(df)),
        "late": int(len(get_late_orders(df))),
        "avg_time": round(float(df['delivery_time_mins'].mean()), 2) if len(df)>0 else 0,
        "avg_amount": round(float(df['order_amount'].mean()), 2) if len(df)>0 else 0
    }
