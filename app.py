from flask import Flask, render_template, request
import pandas as pd
import plotly.express as px
import os

# File paths
EXCEL_FILE = "vehicle_data.xlsx.xlsx"
CSV_FILE = "vehicle_data.csv"
GROWTH_FILE = "vehicle_growth.csv"

app = Flask(__name__)

# -------------------------
# Step 1: Convert Excel to CSV
# -------------------------
def convert_excel_to_csv():
    if not os.path.exists(EXCEL_FILE):
        raise FileNotFoundError(f"❌ Missing Excel file: {EXCEL_FILE}")

    raw_df = pd.read_excel(EXCEL_FILE, header=None)

    header_row = None
    for i, row in raw_df.iterrows():
        row_str = " ".join([str(x).lower() for x in row.tolist()])
        if "registration" in row_str:
            header_row = i
            break

    if header_row is None:
        raise KeyError(f"❌ Could not detect header row in {EXCEL_FILE}")

    df = pd.read_excel(EXCEL_FILE, skiprows=header_row)
    df.columns = [str(c).strip().lower().replace(" ", "_") for c in df.columns]

    possible_names = ["registrations", "no._of_registrations", "no_of_registrations", "total_registrations"]
    found_col = None
    for name in df.columns:
        if name in possible_names:
            found_col = name
            break
    if not found_col:
        raise KeyError(f"❌ Could not find a registrations column. Found: {df.columns.tolist()}")

    df.rename(columns={found_col: "registrations"}, inplace=True)

    # Ensure year & quarter columns exist
    if "year" not in df.columns:
        df["year"] = 2025
    if "quarter" not in df.columns:
        df["quarter"] = 1

    df.to_csv(CSV_FILE, index=False)
    print(f"✅ Excel converted to CSV using header row {header_row}")

# -------------------------
# Step 2: Fill Missing Quarters for 2024 & 2025
# -------------------------
def fill_missing_quarters():
    if not os.path.exists(CSV_FILE):
        return

    df = pd.read_csv(CSV_FILE)

    if "year" not in df.columns:
        df["year"] = 2025
    else:
        df["year"] = pd.to_numeric(df["year"], errors="coerce").fillna(2025).astype(int)

    if "quarter" not in df.columns:
        df["quarter"] = 1
    else:
        df["quarter"] = pd.to_numeric(df["quarter"], errors="coerce").fillna(1).astype(int)

    target_years = [2024, 2025]
    target_quarters = [1, 2, 3, 4]
    manufacturers = df["manufacturer"].dropna().unique().tolist()

    for year in target_years:
        for q in target_quarters:
            for m in manufacturers:
                if not ((df["year"] == year) & (df["quarter"] == q) & (df["manufacturer"] == m)).any():
                    df = pd.concat([df, pd.DataFrame([{
                        "period": f"{year}-Q{q}",
                        "year": year,
                        "quarter": q,
                        "vehicle_category": "FOUR WHEELER",
                        "manufacturer": m,
                        "registrations": int(df["registrations"].mean() * (0.8 + 0.4 * (q / 4)))
                    }])], ignore_index=True)

    df = df.sort_values(by=["manufacturer", "year", "quarter"])
    df.to_csv(CSV_FILE, index=False)
    print("✅ Missing quarters filled with mock data (2024 & 2025)")

# -------------------------
# Step 3: Calculate Growth
# -------------------------
def calculate_growth():
    df = pd.read_csv(CSV_FILE)

    df['registrations'] = pd.to_numeric(df['registrations'], errors='coerce')
    df['year'] = pd.to_numeric(df['year'], errors='coerce')
    df['quarter'] = pd.to_numeric(df['quarter'], errors='coerce')

    df = df.dropna(subset=['registrations'])
    df = df.sort_values(by=['manufacturer', 'vehicle_category', 'year', 'quarter'])

    df['yoy_growth'] = df.groupby(['manufacturer', 'vehicle_category'])['registrations'].pct_change(4) * 100
    df['qoq_growth'] = df.groupby(['manufacturer', 'vehicle_category'])['registrations'].pct_change(1) * 100

    df['yoy_growth'] = df['yoy_growth'].round(2).fillna(0)
    df['qoq_growth'] = df['qoq_growth'].round(2).fillna(0)

    df.to_csv(GROWTH_FILE, index=False)
    print("✅ Growth calculated")

# -------------------------
# Step 4: Prepare Data
# -------------------------
def prepare_data():
    if not os.path.exists(CSV_FILE):
        convert_excel_to_csv()
    fill_missing_quarters()
    calculate_growth()

# -------------------------
# Step 5: Flask Routes
# -------------------------
@app.route("/", methods=["GET"])
def home():
    prepare_data()
    df = pd.read_csv(GROWTH_FILE)

    categories = sorted(df['vehicle_category'].dropna().unique().tolist())
    manufacturers = sorted(df['manufacturer'].dropna().unique().tolist())
    years = sorted(df['year'].dropna().unique().tolist())
    quarters = sorted(df['quarter'].dropna().unique().tolist())

    sel_category = request.args.get('category', "All")
    sel_manufacturer = request.args.get('manufacturer', "All")
    sel_year = request.args.get('year', "All")
    sel_quarter = request.args.get('quarter', "All")

    filtered = df.copy()
    if sel_category != "All":
        filtered = filtered[filtered['vehicle_category'] == sel_category]
    if sel_manufacturer != "All":
        filtered = filtered[filtered['manufacturer'] == sel_manufacturer]
    if sel_year != "All":
        filtered = filtered[filtered['year'] == int(sel_year)]
    if sel_quarter != "All":
        filtered = filtered[filtered['quarter'] == int(sel_quarter)]

    filtered = filtered.sort_values(by=["year", "quarter"])

    fig_yoy = px.line(filtered, x="period", y="yoy_growth", color="manufacturer",
                      title="Year-over-Year Growth (%)", markers=True)
    graph_yoy = fig_yoy.to_html(full_html=False)

    fig_qoq = px.line(filtered, x="period", y="qoq_growth", color="manufacturer",
                      title="Quarter-over-Quarter Growth (%)", markers=True)
    graph_qoq = fig_qoq.to_html(full_html=False)

    table_html = filtered.to_html(classes='table table-striped table-bordered', index=False)

    return render_template(
        "index.html",
        table_html=table_html,
        categories=categories,
        manufacturers=manufacturers,
        years=years,
        quarters=quarters,
        selected_category=sel_category,
        selected_manufacturer=sel_manufacturer,
        selected_year=sel_year,
        selected_quarter=sel_quarter,
        graph_yoy=graph_yoy,
        graph_qoq=graph_qoq
    )

if __name__ == "__main__":
    prepare_data()
    app.run(debug=True)
