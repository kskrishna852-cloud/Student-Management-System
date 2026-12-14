# 🎓 Student Management System (Python CLI)

A comprehensive, menu-driven **Student Management System** built in Python with persistent JSON storage. Designed for schools (Classes 1–12), this application handles end-to-end student lifecycles—from admission, stream selection, and marks calculation to attendance tracking, fee management, automated report card generation, and data backups.

## ✨ Key Features

### 👨‍🎓 Student Enrollment & Records

* **Add & Update Students:** Store student IDs, names, father's names, current class (1–12), admission year, and auto-calculated Indian academic session (e.g., `2026-27`, starting April).

* **Search & Filter:** Look up individual students by ID or list all students enrolled in a specific class.

* **Academic Promotion:** Automatically archive a passing student's marks into `Previous Records` and promote them to the next class while resetting current-year subjects.

### 📊 Examinations, Streams & Analytics

* **Class & Stream-Specific Subjects:**

  * **Classes 1–10:** Maths, Science, Social Science, Sanskrit, Hindi, English.

  * **Classes 11–12:** Supports **Science** (PCM), **Biology** (PCB), **Arts**, and **Commerce** streams.

* **Automated Grading & Pass/Fail Logic:** Evaluates subject-wise pass status ($\ge 33$ marks), total marks, percentage, and letter grades (`A+` through `F`).

* **Rankings & Toppers:** Generates tie-aware class rankings, Top 3 class topper lists, and subject-wise performance breakdowns (`Excellent` to `Needs Improvement`).

* **Exportable Report Cards:** Generates formatted `.txt` report cards saved automatically in a `Reports/` directory.

### 📅 Attendance & Fee Management

* **Daily Attendance Tracking:** Mark daily `P` (Present) or `A` (Absent) records and view overall attendance percentages.

* **Fee Ledger:** Set total student fees, record partial or full payments with dates, track pending balances, and audit complete payment histories.

### 💾 Persistence & Disaster Recovery

* **Auto-Save JSON Database:** Automatically creates and updates `students.json` on every transaction.

* **One-Click Backup & Restore:** Back up student records to `Backup/students_backup.json` and restore them safely whenever needed.

## 🛠️ Tech Stack & Requirements

* **Language:** Python 3.7+

* **Dependencies:** Uses only Python's built-in standard library (`json`, `os`, `datetime`)—no external `pip` installations required.

## 🚀 Getting Started

### 1. Clone the Repository

```
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>

```

### 2. Run the Application

```
python main.py

```

*(Replace `main.py` with whatever filename you saved your Python script as.)*

## 📂 Project Structure

When you run the application and use its features, it automatically organizes generated files into the following structure:

```
├── main.py                  # Core application source code
├── students.json            # Primary auto-saved student database
├── Reports/                 # Generated text report cards
│   └── Report_Card_101.txt
└── Backup/                  # Backup snapshots
    └── students_backup.json

```

## 📋 Menu Options Overview

| Option | Feature | Option | Feature | 
| ----- | ----- | ----- | ----- | 
| **1** | Add Student | **12** | Mark Attendance | 
| **2** | View All Students | **13** | View Attendance | 
| **3** | Add / Update Marks | **14** | Set Student Fees | 
| **4** | Check Result | **15** | Pay Student Fees | 
| **5** | Previous Academic Records | **16** | View Fee Details | 
| **6** | Promote Student | **17** | Subject-wise Performance | 
| **7** | Student Ranking | **18** | Class-wise Topper List | 
| **8** | Update Student Details | **19** | Generate Student Report Card | 
| **9** | Delete Student | **20** | Backup Student Data | 
| **10** | Search Student | **21** | Restore Student Data | 
| **11** | Class-wise Student List | **22** | Exit | 

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to fork this repository and submit a pull request.

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).