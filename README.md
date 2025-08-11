# Vehicle Registration Dashboard 🚗📊

## 📌 Project Overview
This project is an **interactive dashboard** for vehicle registration data, designed with an **investor-friendly view**.  
It uses **Python**, **Flask**, and **Pandas** for backend processing, and displays **Year-over-Year (YoY)** and **Quarter-over-Quarter (QoQ)** growth for:
- Total vehicles by category (2W, 3W, 4W)
- Manufacturer-wise registrations

---

## 🛠️ Features
- **Dynamic Filters** → Filter by year, quarter, category, and manufacturer  
- **Growth Analysis** → Calculates YoY & QoQ growth automatically  
- **Missing Data Handling** → Fills missing quarters with mock data for smooth graphs  
- **Excel/CSV Data Support** → Reads from `vehicle_data.xlsx`  
- **Interactive Graphs** → Trends visualization for investors

---

## 📂 Project Structure
Kartikee/
# Vehicle Registration Dashboard 🚗📊

## 📌 Project Overview
This project is an **interactive dashboard** for vehicle registration data, designed with an **investor-friendly view**.  
It uses **Python**, **Flask**, and **Pandas** for backend processing, and displays **Year-over-Year (YoY)** and **Quarter-over-Quarter (QoQ)** growth for:
- Total vehicles by category (2W, 3W, 4W)
- Manufacturer-wise registrations

---

## 🛠️ Features
- **Dynamic Filters** → Filter by year, quarter, category, and manufacturer  
- **Growth Analysis** → Calculates YoY & QoQ growth automatically  
- **Missing Data Handling** → Fills missing quarters with mock data for smooth graphs  
- **Excel/CSV Data Support** → Reads from `vehicle_data.xlsx`  
- **Interactive Graphs** → Trends visualization for investors

---

## 📂 Project Structure
Kartikee/
│── templates/ # HTML templates for dashboard
│── app.py # Flask app entry point
│── main.py # Main logic for dashboard
│── process_data.py # Data processing functions
│── convert_excel_to_csv.py # Utility for converting Excel to CSV
│── vehicle_data.xlsx # Raw vehicle registration data
│── vehicle_growth.xlsx # Growth data (generated)
│── requirements.txt # Python dependencies

## 📦 Installation & Setup

1️⃣ Clone the Repository
```bash
git clone https://github.com/kartikeeparab/vehicle-registration-dashboard.git
cd vehicle-registration-dashboard

2️⃣ Create Virtual Environment (Optional but Recommended)
     python -m venv venv
     venv\Scripts\activate   # On Windows

3️⃣ Install Dependencies
     pip install -r requirements.txt

4️⃣ Run the Dashboard
     python app.py
     Open your browser and go to: http://127.0.0.1:5000

📊 Example Insights
Growth trends show consistent increases in EV 2W category
Top manufacturers leading in 2025 are expanding aggressively
Quarterly dips indicate possible seasonal demand patterns

📜 License
This project is open-source and available for educational purposes.

## 📦 Installation & Setup

1️⃣ Clone the Repository
```bash
git clone https://github.com/kartikeeparab/vehicle-registration-dashboard.git
cd vehicle-registration-dashboard

2️⃣ Create Virtual Environment (Optional but Recommended)
     python -m venv venv
     venv\Scripts\activate   # On Windows

3️⃣ Install Dependencies
     pip install -r requirements.txt

4️⃣ Run the Dashboard
     python app.py
     Open your browser and go to: http://127.0.0.1:5000

📊 Example Insights
1. Growth trends show consistent increases in EV 2W category
2. Top manufacturers leading in 2025 are expanding aggressively
3. Quarterly dips indicate possible seasonal demand patterns

📜 License
This project is open-source and available for educational purposes.
