# Student Performance Analysis

A beginner-friendly Data Analytics project using **Python, Pandas, MySQL, Excel, and Matplotlib**.

## Project features
- Reads student marks and attendance from a CSV dataset.
- Calculates total marks, percentage, grade, and pass/fail result.
- Displays overall KPIs and subject-wise averages.
- Finds the top-performing students.
- Creates three charts using Matplotlib.
- Exports detailed results and summary sheets to an Excel workbook.
- Optionally loads the raw student records into MySQL.

## Folder structure
```text
Student_Performance_Analysis/
├── data/
│   └── student_performance.csv
├── outputs/
├── main.py
├── schema.sql
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 1. Requirements
- Python 3.10 or newer
- VS Code (recommended)
- MySQL Server + MySQL Workbench (only if using MySQL)

## 2. Open the project in VS Code
Open this folder in VS Code, then open Terminal.

## 3. Create and activate a virtual environment (Windows)
```powershell
python -m venv .venv
.venv\Scripts\activate
```

## 4. Install libraries
```powershell
pip install -r requirements.txt
```

## 5. Run the project
```powershell
python main.py
```
The Excel report, calculated CSV, and charts will be created inside `outputs/`.

## 6. Optional: connect MySQL
1. Start MySQL Server.
2. Open MySQL Workbench and run the SQL in `schema.sql`.
3. Copy `.env.example` to a new file named `.env`.
4. Enter your own MySQL host, username, password, and database in `.env`.
5. Run `python main.py` again.

**Important:** Never upload `.env` or your database password to GitHub. `.gitignore` already excludes `.env`.

## Dataset columns
`student_id`, `student_name`, `class_name`, `gender`, five subject marks, and `attendance`.
Marks and attendance are represented as values from 0 to 100. The included data is fictional sample data.

## GitHub upload
```bash
git init
git add .
git commit -m "Add Student Performance Analysis project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/Student-Performance-Analysis.git
git push -u origin main
```

## Resume description
**Student Performance Analysis | Python, Pandas, MySQL, Excel, Matplotlib**
Analyzed student marks and attendance data, calculated performance metrics and grades, identified top performers, visualized subject-wise results, and generated an Excel analysis report. Integrated MySQL for structured data storage.
