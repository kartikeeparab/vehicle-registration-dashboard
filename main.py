import subprocess
import pandas as pd
import webbrowser
import os
import time

# Step 1: Convert Excel(s) to CSV
print("\n=== STEP 1: Converting Excel files to CSV ===")
subprocess.run(["python", "convert_excel_to_csv.py"])

# Step 2: Fill missing quarters for 2024 & 2025
print("\n=== STEP 2: Filling missing quarters for 2024 & 2025 ===")
if os.path.exists("vehicle_data.csv"):
    df = pd.read_csv("vehicle_data.csv")

    needed_cols = ['period', 'year', 'quarter', 'vehicle_category', 'manufacturer', 'registrations']
    for col in needed_cols:
        if col not in df.columns:
            raise ValueError(f"Missing column in vehicle_data.csv: {col}")

    target_years = [2024, 2025]
    target_quarters = [1, 2, 3, 4]
    manufacturers = df['manufacturer'].dropna().unique().tolist()

    for year in target_years:
        for q in target_quarters:
            for m in manufacturers:
                if not ((df['year'] == year) & (df['quarter'] == q) & (df['manufacturer'] == m)).any():
                    df = pd.concat([df, pd.DataFrame([{
                        'period': f"{year}-Q{q}",
                        'year': year,
                        'quarter': q,
                        'vehicle_category': 'FOUR WHEELER',
                        'manufacturer': m,
                        'registrations': int(df['registrations'].mean() * (0.8 + 0.4 * (q / 4)))
                    }])], ignore_index=True)

    df = df.sort_values(by=['manufacturer', 'year', 'quarter'])
    df.to_csv("vehicle_data.csv", index=False)
    print("✅ Missing quarters filled.")

# Step 3: Process data for YoY & QoQ
print("\n=== STEP 3: Calculating YoY & QoQ ===")
subprocess.run(["python", "process_data.py"])

# Step 4: Start Flask app
print("\n=== STEP 4: Starting Flask dashboard ===")
flask_process = subprocess.Popen(["python", "app.py"])
time.sleep(3)

# Step 5: Open in browser
url = "http://127.0.0.1:5000"
print(f"🌐 Opening browser at {url}")
webbrowser.open(url)

try:
    flask_process.wait()
except KeyboardInterrupt:
    print("\n🛑 Stopping Flask app...")
    flask_process.terminate()
