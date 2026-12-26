# Student Grade Calculator

A comprehensive, menu-driven Python application built in **Google Colab** to manage student academic records, perform detailed performance analysis, check attendance and scholarship eligibility, handle re-examinations, and export results to CSV.

---

## Project Overview

The **Student Grade Calculator** automates and simplifies academic record management. Moving beyond basic grade computation, it combines input validation, exception handling, comparative analytics, and file handling inside an interactive console application.

* **Author:** A Harinath (Roll No: 20)
* **Course:** 3rd Year BCA Data Science
* **Institution:** Kakinada Aditya Degree College, Srikakulam (Affiliated with Dr. B.R. Ambedkar University)
* **Environment:** Google Colab (Python 3)
* **Notebook:** `Mini_project_advanced_grade_calculator.ipynb`

---

## Subjects & Grading Criteria

Each student is evaluated across **5 subjects** (maximum **100 marks** each, **500 marks** total):

1. Python
2. Mathematics
3. English
4. Physics
5. Data Analytics

### Grade Scale

| Average Marks | Grade |
| :--- | :---: |
| 90 – 100 | A+ |
| 80 – 89 | A |
| 70 – 79 | B |
| 60 – 69 | C |
| 50 – 59 | D |
| Below 50 | F |

* **Pass / Fail Rule:** A student must score at least **40 marks** in every subject to pass. Scoring below 40 in even one subject results in an overall **FAIL**.

---

## Key Features

### 1. Student Management & Grading
* **Student Registration:** Add student profiles with unique, non-empty roll numbers, names, marks, and attendance percentage.
* **Individual Student Result:** Search by roll number to view subject-wise marks, total marks, average, highest/lowest subject scores, grade, attendance, academic result, and exam eligibility.
* **Display All Students:** View a summary of all registered student records.
* **Delete Student Record:** Remove a record by roll number with clear handling if the student is not found.
* **Re-examination Management:** Identify students who failed one or more subjects (below 40), allow mark updates **only** for failed subjects, and automatically recalculate totals, averages, grades, and results.

### 2. Performance Analytics
* **Class Performance Analysis:** Displays total students, overall class average, highest and lowest averages, passed/failed counts, and class pass percentage.
* **Class Topper:** Identifies the student with the highest overall average marks.
* **Subject-Wise Performance Analysis:** Shows average, highest, and lowest marks, subject topper, and pass/fail counts for each subject.
* **Student Ranking System:** Sorts students by descending average using **competition ranking** (equal averages share the same rank, e.g., `1, 2, 3, 3, 5`).
* **Student Comparison:** Side-by-side comparison of two students across all five subjects and overall averages.

### 3. Eligibility Rules
* **Attendance Eligibility:** Requires at least **75% attendance** to be eligible for the final examination (reported separately from academic pass/fail status).
* **Scholarship Eligibility:** Evaluates students who satisfy all of the following:
  * Overall average **85 or above**
  * Mathematics marks **80 or above**
  * Python marks **80 or above**
  * Passed **all** subjects

### 4. Data Integrity & Export
* **Input Validation:** Blocks empty or duplicate roll numbers, rejects numeric-only names, and restricts marks and attendance to `0–100`. Invalid mark entries re-prompt without restarting registration.
* **Error Handling:** Uses `try-except` blocks to catch non-numeric and invalid menu inputs so the program keeps running without crashing.
* **CSV Export:** Exports complete student records and calculated results to `student_results.csv` using Python's built-in `csv` module.

---

## Python Concepts Used

| Concept | Implementation |
| :--- | :--- |
| **Control Flow** | Menu-driven `while` loops and `if-elif-else` branching for navigation, grading, and eligibility rules |
| **Tuples, Lists & Dictionaries** | Fixed subject names (tuple), subject-wise marks (list), and student records keyed by roll number (dictionary) |
| **Functions & Modularity** | Separate functions for each menu operation, calculation, validation, and report |
| **Loops & Sorting** | `for` loops / nested loops for subject analytics and sorting logic for competition ranking |
| **String Operations** | Formatted console reports and name validation |
| **Exception Handling** | `try-except` blocks for safe numeric parsing and crash-free execution |
| **File Handling** | Python's `csv` module to export structured results to `student_results.csv` |

---

## How to Run in Google Colab

1. Open `Mini_project_advanced_grade_calculator.ipynb` in **Google Colab** (or clone this repository and upload the notebook):
   ```bash
   git clone [https://github.com/hari-0423/student-grade-calculator.git](https://github.com/hari-0423/student-grade-calculator.git)
   ```
2. Click **Runtime → Run all** (or press `Ctrl + F9` / `Cmd + F9`).
3. Use the interactive console menu below the code cell to register students, view results, run analytics, check eligibility, or handle re-examinations.
4. Select the **Export to CSV** option to generate `student_results.csv` in Colab's **Files** panel for download.

---

## Future Enhancements

* **Data Visualization:** Add `matplotlib` or `seaborn` charts for grade distributions and subject-wise averages.
* **Persistent Storage:** Upgrade from in-memory dictionaries and CSV export to SQLite for permanent record storage.
* **Web Interface:** Build an interactive frontend using Streamlit or Gradio.

---

## License

Created for academic and educational purposes.
