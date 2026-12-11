import pandas as pd
import openpyxl
from pathlib import Path

base = Path(__file__).parent
print(base)
sales = pd.DataFrame([
    {"id": "001", "rep": "Alice", "dept": "North", "amount": 1500},
    {"id": "002", "rep": "Bob",   "dept": "South", "amount": 800},
    {"id": "003", "rep": "Cara",  "dept": "North", "amount": 2200},
])

# index=False avoids writing an extra 0, 1, 2 column
sales.to_excel(base / "monthly_report.xlsx", sheet_name="Sales", index=False)

xl = pd.ExcelFile(base / "monthly_report.xlsx")
print("Sheets:", xl.sheet_names)         

df = xl.parse("Sales", dtype={"id": str}) 
print(df.columns.tolist())                
print(df.head())                          


