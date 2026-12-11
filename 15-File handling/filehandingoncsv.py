import csv
from pathlib import Path

path = Path("employees.csv")

# Writing with DictWriter (safer than index-based writer)
rows = [
    {"id": "001", "name": "Alice", "dept": "Engineering", "salary": 95000},
    {"id": "002", "name": "Bob", "dept": "Sales", "salary": 78000},
]

with path.open("w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "name", "dept", "salary"])
    writer.writeheader()
    writer.writerows(rows)

# Reading with DictReader
with path.open("r", newline="", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["id"], row["name"], int(row["salary"]))

