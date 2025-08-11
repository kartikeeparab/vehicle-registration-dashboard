import pandas as pd
import os

def calculate_growth(in_csv="vehicle_data.csv", out_csv="vehicle_growth.csv"):
    if not os.path.exists(in_csv):
        print(f"❌ File {in_csv} not found.")
        return None

    df = pd.read_csv(in_csv)
    df['registrations'] = pd.to_numeric(df['registrations'], errors='coerce')
    df['year'] = pd.to_numeric(df['year'], errors='coerce')
    df['quarter'] = pd.to_numeric(df['quarter'], errors='coerce')
    df = df.dropna(subset=['registrations'])

    df = df.sort_values(by=['manufacturer', 'vehicle_category', 'year', 'quarter'])

    df['yoy_growth'] = df.groupby(['manufacturer', 'vehicle_category'])['registrations'].pct_change(4) * 100
    df['qoq_growth'] = df.groupby(['manufacturer', 'vehicle_category'])['registrations'].pct_change(1) * 100

    df['yoy_growth'] = df['yoy_growth'].round(2).fillna(0)
    df['qoq_growth'] = df['qoq_growth'].round(2).fillna(0)

    df.to_csv(out_csv, index=False)
    print(f"✅ Saved growth data to {out_csv}")
    return df
