import pandas as pd, time, json, random
from pathlib import Path
from tracker import clean_data

def main():
    start = time.time()
    # Create Messy 40,000 records
    data = []
    for i in range(40000):
        data.append({
            "order_id": i+1,
            "city": random.choice(['Hyderabad','Bangalore','Chennai','Mumbai', None]),
            "order_amount": random.choice([random.randint(100,2000), None]),
            "delivery_time_mins": random.choice([random.randint(15,70), None]),
            "status": random.choice(['delivered','cancelled'])
        })
    df = pd.DataFrame(data)
    print(f"Before Cleaning: {len(df)}, Nulls: {int(df.isnull().sum().sum())}")

    df_clean = clean_data(df)
    # Group Analytics
    by_city = df_clean.groupby('city').agg(
        total_orders=('order_id','count'),
        avg_amount=('order_amount','mean'),
        avg_time=('delivery_time_mins','mean')
    ).round(2).to_dict('index')

    summary = {
        "total_before": 40000,
        "total_after": int(len(df_clean)),
        "late": int(len(df_clean[df_clean['delivery_time_mins']>45])),
        "by_city": by_city,
        "processing_time_seconds": round(time.time()-start, 2)
    }
    Path("output").mkdir(exist_ok=True)
    with open("output/eda_summary.json","w") as f:
        json.dump(summary, f, indent=2, default=str)
    print(summary)

if __name__ == "__main__":
    main()
