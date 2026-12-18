"""
Student Performance Analysis
Run: python main.py
The project always analyzes the CSV sample. If MySQL credentials are configured,
it also creates/replaces the students table and loads the data into MySQL.
"""
from pathlib import Path
import os
import pandas as pd
import matplotlib.pyplot as plt
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "student_performance.csv"
OUTPUT_DIR = ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

SUBJECTS = ["math", "science", "english", "computer", "social_science"]

def load_data():
    df = pd.read_csv(DATA_FILE)
    for col in SUBJECTS + ["attendance"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df[SUBJECTS + ["attendance"]] = df[SUBJECTS + ["attendance"]].fillna(0)
    df["total_marks"] = df[SUBJECTS].sum(axis=1)
    df["percentage"] = (df["total_marks"] / (len(SUBJECTS) * 100) * 100).round(2)
    df["result"] = df["percentage"].apply(lambda x: "Pass" if x >= 40 else "Fail")
    df["grade"] = df["percentage"].apply(assign_grade)
    return df

def assign_grade(value):
    if value >= 90: return "A+"
    if value >= 80: return "A"
    if value >= 70: return "B"
    if value >= 60: return "C"
    if value >= 50: return "D"
    if value >= 40: return "E"
    return "F"

def print_summary(df):
    print("\n========== STUDENT PERFORMANCE SUMMARY ==========")
    print(f"Total students       : {len(df)}")
    print(f"Class average        : {df['percentage'].mean():.2f}%")
    print(f"Highest percentage   : {df['percentage'].max():.2f}%")
    print(f"Lowest percentage    : {df['percentage'].min():.2f}%")
    print(f"Pass students        : {(df['result'] == 'Pass').sum()}")
    print(f"Fail students        : {(df['result'] == 'Fail').sum()}")
    print(f"Average attendance   : {df['attendance'].mean():.2f}%")
    print("\nSubject-wise average:")
    print(df[SUBJECTS].mean().round(2).to_string())
    print("\nTop 5 students:")
    print(df.nlargest(5, "percentage")[["student_name", "percentage", "grade"]].to_string(index=False))

def create_charts(df):
    # 1. Subject average chart
    averages = df[SUBJECTS].mean().sort_values(ascending=False)
    plt.figure(figsize=(9, 5))
    averages.plot(kind="bar")
    plt.title("Average Marks by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "subject_wise_average.png", dpi=150)
    plt.close()

    # 2. Student percentage chart
    ordered = df.sort_values("percentage", ascending=False)
    plt.figure(figsize=(10, 5))
    plt.bar(ordered["student_name"], ordered["percentage"])
    plt.title("Student-wise Percentage")
    plt.xlabel("Student")
    plt.ylabel("Percentage")
    plt.xticks(rotation=45, ha="right")
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "student_percentages.png", dpi=150)
    plt.close()

    # 3. Pass/fail chart
    counts = df["result"].value_counts()
    plt.figure(figsize=(6, 6))
    plt.pie(counts, labels=counts.index, autopct="%1.1f%%", startangle=90)
    plt.title("Pass vs Fail")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "pass_fail.png", dpi=150)
    plt.close()

def export_excel(df):
    summary = pd.DataFrame({
        "Metric": ["Total Students", "Average Percentage", "Pass Students",
                   "Fail Students", "Average Attendance"],
        "Value": [len(df), round(df["percentage"].mean(), 2),
                  int((df["result"] == "Pass").sum()),
                  int((df["result"] == "Fail").sum()),
                  round(df["attendance"].mean(), 2)]
    })
    subject_summary = df[SUBJECTS].mean().round(2).rename("Average Marks").reset_index()
    subject_summary.columns = ["Subject", "Average Marks"]
    with pd.ExcelWriter(OUTPUT_DIR / "student_analysis_report.xlsx", engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Student Results", index=False)
        summary.to_excel(writer, sheet_name="Overall Summary", index=False)
        subject_summary.to_excel(writer, sheet_name="Subject Summary", index=False)
    print(f"\nExcel report saved: {OUTPUT_DIR / 'student_analysis_report.xlsx'}")

def load_to_mysql(df):
    load_dotenv(ROOT / ".env")
    required = ["DB_HOST", "DB_USER", "DB_PASSWORD", "DB_NAME"]
    if not all(os.getenv(key) for key in required):
        print("\nMySQL skipped: configure DB settings in a .env file (see .env.example).")
        return
    try:
        import mysql.connector
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )
        cursor = connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                student_id INT PRIMARY KEY,
                student_name VARCHAR(100) NOT NULL,
                class_name VARCHAR(30), gender VARCHAR(15),
                math DECIMAL(5,2), science DECIMAL(5,2),
                english DECIMAL(5,2), computer DECIMAL(5,2),
                social_science DECIMAL(5,2), attendance DECIMAL(5,2)
            )
        """)
        cursor.execute("DELETE FROM students")
        insert_sql = """INSERT INTO students
            (student_id, student_name, class_name, gender, math, science,
             english, computer, social_science, attendance)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"""
        columns = ["student_id", "student_name", "class_name", "gender"] + SUBJECTS + ["attendance"]
        records = [tuple(row) for row in df[columns].itertuples(index=False, name=None)]
        cursor.executemany(insert_sql, records)
        connection.commit()
        print(f"MySQL: successfully inserted {cursor.rowcount} student records.")
    except Exception as error:
        print(f"MySQL connection/load failed: {error}")
    finally:
        try:
            cursor.close()
            connection.close()
        except Exception:
            pass

def main():
    df = load_data()
    print_summary(df)
    create_charts(df)
    export_excel(df)
    load_to_mysql(df)
    # Save calculated dataset for reuse
    df.to_csv(OUTPUT_DIR / "student_results_with_analysis.csv", index=False)
    print(f"Charts and CSV saved in: {OUTPUT_DIR.resolve()}")
    print("\nAnalysis completed successfully!")

if __name__ == "__main__":
    main()
