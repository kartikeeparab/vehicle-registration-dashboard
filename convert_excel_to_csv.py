import pandas as pd
import glob
import re
import os

def infer_category(fname):
    name = fname.lower()
    if "2w" in name or "two" in name:
        return "TWO WHEELER"
    if "3w" in name or "three" in name:
        return "THREE WHEELER"
    if "4w" in name or "four" in name:
        return "FOUR WHEELER"
    return "UNKNOWN"

def convert_excels(folder_path=".", out_csv="vehicle_data.csv"):
    all_data = []
    excel_files = glob.glob(os.path.join(folder_path, "*.xlsx"))

    if not excel_files:
        print("⚠️ No Excel files found.")
        return None

    for excel_file in excel_files:
        print(f"\nProcessing: {os.path.basename(excel_file)}")

        match = re.search(r"Q([1-4])[_-](\d{4})", excel_file)
        if match:
            quarter = int(match.group(1))
            year = int(match.group(2))
        else:
            print("No Qx_YYYY found in filename. Please enter manually:")
            year = int(input("Enter year (e.g., 2025): ").strip())
            quarter = int(input("Enter quarter (1-4): ").strip())

        category = infer_category(os.path.basename(excel_file))

        df = pd.read_excel(excel_file, skiprows=4)
        df = df.dropna(how='all')
        df.columns = df.columns.str.replace('\xa0', ' ', regex=True).str.strip()

        manufacturer_col = df.columns[0]
        registrations_col = df.columns[-1]

        df = df.rename(columns={manufacturer_col: 'manufacturer', registrations_col: 'registrations'})
        df['registrations'] = df['registrations'].astype(str).str.replace(',', '', regex=False)
        df['registrations'] = pd.to_numeric(df['registrations'], errors='coerce')

        df = df[df['manufacturer'].notna()]
        df = df[~df['manufacturer'].astype(str).str.contains('TOTAL', case=False)]

        df['year'] = year
        df['quarter'] = quarter
        df['vehicle_category'] = category
        df['period'] = df['year'].astype(str) + "-Q" + df['quarter'].astype(str)

        df = df[['period', 'year', 'quarter', 'vehicle_category', 'manufacturer', 'registrations']]
        all_data.append(df)

    if all_data:
        final_df = pd.concat(all_data).sort_values(by=['year', 'quarter', 'manufacturer'])
        final_df.to_csv(out_csv, index=False)
        print(f"\n✅ Final combined CSV saved as {out_csv}")
        return final_df
    return None

if __name__ == "__main__":
    convert_excels()
