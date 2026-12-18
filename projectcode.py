# ============================================================
#              STUDENT GRADE CALCULATOR
# ============================================================

import csv
#from google.colab import files

# Tuple: Stores fixed subject names
SUBJECTS = ("Python", "Mathematics", "English", "Physics", "Data Analytics")

# Dictionary: Stores all student records
students = {}


# ------------------------------------------------------------
# FUNCTION 1: Calculate grade based on average marks
# ------------------------------------------------------------
def calculate_grade(average):

    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


# ------------------------------------------------------------
# FUNCTION 2: Calculate student results
# ------------------------------------------------------------
def calculate_result(marks):

    total = sum(marks)
    average = total / len(marks)

    highest = max(marks)
    lowest = min(marks)

    grade = calculate_grade(average)

    if lowest >= 40:
        status = "PASS"
    else:
        status = "FAIL"

    return total, average, highest, lowest, grade, status


# ------------------------------------------------------------
# FUNCTION 3: Add a new student (with strict validations)
# ------------------------------------------------------------
def add_student():

    while True:
        roll_no = input("\nEnter Student Roll Number: ").strip()
        if not roll_no:
            print("Roll number cannot be empty! Please try again.")
            continue
        if roll_no in students:
            print("Student with this roll number already exists! Use a different roll number.")
            return
        break

    while True:
        name = input("Enter Student Name: ").strip()
        if not name:
            print("Name cannot be empty! Please try again.")
            continue
        if name.isdigit():
            print("Student name cannot contain only numbers! Please try again.")
            continue
        break

    marks = []
    print("\nEnter marks for each subject (0-100):")

    # For loop: Collect marks subject by subject with strict validations
    for subject in SUBJECTS:
        while True:
            try:
                mark_input = input(f"Enter {subject} marks: ").strip()
                mark = float(mark_input)
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Invalid input! Please enter a valid numeric value.")

    # Collect attendance percentage with strict validations
    while True:
        try:
            attendance_input = input("Enter Student Attendance Percentage (0-100%): ").strip()
            attendance = float(attendance_input)
            if 0 <= attendance <= 100:
                break
            else:
                print("Attendance must be between 0 and 100.")
        except ValueError:
            print("Invalid input! Please enter a valid numeric value for attendance.")

    # Dictionary: Store student information
    students[roll_no] = {
        "name": name,
        "marks": marks,
        "attendance": attendance
    }

    print("\nStudent added successfully!")


# ------------------------------------------------------------
# FUNCTION 4: Display individual student result
# ------------------------------------------------------------
def display_student():

    roll_no = input("\nEnter Roll Number: ").strip()

    if not roll_no:
        print("Roll number cannot be empty!")
        return

    if roll_no not in students:
        print("Student not found! No record exists for this roll number.")
        return

    student = students[roll_no]

    name = student["name"]
    marks = student["marks"]
    attendance = student.get("attendance", 0.0)

    total, average, highest, lowest, grade, status = calculate_result(marks)
    exam_eligibility = "ELIGIBLE" if attendance >= 75 else "NOT ELIGIBLE"

    print("\n========== STUDENT RESULT ==========")

    print("Roll Number :", roll_no)
    print("Name        :", name)
    print("Attendance  :", f"{attendance}%")
    print("Exam Status :", exam_eligibility)

    print("\nSubject-wise Marks:")

    # Loop through tuple and list together
    for i in range(len(SUBJECTS)):
        print(f"{SUBJECTS[i]:20} : {marks[i]}")

    print("------------------------------------")
    print("Total Marks :", total, "/", len(SUBJECTS) * 100)
    print("Average     :", round(average, 2))
    print("Highest     :", highest)
    print("Lowest      :", lowest)
    print("Grade       :", grade)
    print("Result      :", status)
    print("====================================")


# ------------------------------------------------------------
# FUNCTION 5: Display all students
# ------------------------------------------------------------
def display_all_students():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    print("\n================================ ALL STUDENTS ================================")

    print(f"{'Roll No':12}{'Name':20}{'Average':12}{'Grade':10}{'Attendance':15}{'Status'}")

    print("-" * 78)

    # Dictionary loop
    for roll_no, student in students.items():

        marks = student["marks"]
        attendance = student.get("attendance", 0.0)

        total, average, highest, lowest, grade, status = calculate_result(marks)

        print(f"{roll_no:12}{student['name']:20}{average:<12.2f}{grade:10}{str(attendance)+'%':15}{status}")

    print("=" * 78)


# ------------------------------------------------------------
# FUNCTION 6: Class performance analysis
# ------------------------------------------------------------
def class_analysis():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    averages = []

    # Collect every student's average
    for student in students.values():

        result = calculate_result(student["marks"])
        averages.append(result[1])

    class_average = sum(averages) / len(averages)

    highest_average = max(averages)
    lowest_average = min(averages)

    passed = 0
    failed = 0

    # Count pass and fail students
    for average in averages:

        if average >= 40:
            passed += 1
        else:
            failed += 1

    total_students = len(students)

    pass_percentage = (passed / total_students) * 100

    print("\n========== CLASS PERFORMANCE ==========")

    print("Total Students :", total_students)
    print("Class Average  :", round(class_average, 2))
    print("Highest Average:", highest_average)
    print("Lowest Average :", lowest_average)
    print("Passed         :", passed)
    print("Failed         :", failed)
    print("Pass Percentage:", round(pass_percentage, 2), "%")

    print("=======================================")


# ------------------------------------------------------------
# FUNCTION 7: Find the class topper
# ------------------------------------------------------------
def find_topper():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    topper_roll = ""
    topper_average = -1

    for roll_no, student in students.items():

        result = calculate_result(student["marks"])
        average = result[1]

        if average > topper_average:
            topper_average = average
            topper_roll = roll_no

    topper = students[topper_roll]

    print("\n========== CLASS TOPPER ==========")
    print("Roll Number :", topper_roll)
    print("Name        :", topper["name"])
    print("Average     :", round(topper_average, 2))
    print("Grade       :", calculate_grade(topper_average))
    print("==================================")


# ------------------------------------------------------------
# FUNCTION 8: Delete a student record
# ------------------------------------------------------------
def delete_student():

    roll_no = input("\nEnter Roll Number to delete: ").strip()

    if not roll_no:
        print("Roll number cannot be empty!")
        return

    if roll_no in students:
        del students[roll_no]
        print("Student record deleted successfully!")
    else:
        print("Student not found! No record matches this roll number.")

# ------------------------------------------------------------
# FUNCTION 9: Update student marks (with validated inputs)
# ------------------------------------------------------------
def update_marks():
    roll_no = input("\nEnter Roll Number to update marks: ").strip()

    if not roll_no:
        print("Roll number cannot be empty!")
        return

    if roll_no not in students:
        print("Student not found! No record matches this roll number.")
        return

    student = students[roll_no]
    print(f"\nUpdating marks for {student['name']} (Roll No: {roll_no})")

    print("\nCurrent Marks:")
    for i in range(len(SUBJECTS)):
        print(f"{i+1}. {SUBJECTS[i]:20} : {student['marks'][i]}")

    while True:
        try:
            choice_input = input(f"\nSelect subject number to update (1-{len(SUBJECTS)}) or 0 to finish: ").strip()
            if not choice_input.isdigit():
                print("Please enter a valid subject index number.")
                continue

            choice = int(choice_input)
            if choice == 0:
                break
            elif 1 <= choice <= len(SUBJECTS):
                subject_idx = choice - 1
                subject_name = SUBJECTS[subject_idx]

                while True:
                    try:
                        new_mark_input = input(f"Enter new marks for {subject_name} (0-100): ").strip()
                        new_mark = float(new_mark_input)
                        if 0 <= new_mark <= 100:
                            student['marks'][subject_idx] = new_mark
                            print(f"Marks for {subject_name} updated successfully!")
                            break
                        else:
                            print("Marks must be between 0 and 100.")
                    except ValueError:
                        print("Please enter a valid numeric mark.")
            else:
                print(f"Please select a valid option (0-{len(SUBJECTS)}).")
        except ValueError:
            print("Please enter a valid subject number.")

# ------------------------------------------------------------
# FUNCTION 10: Student Ranking
# ------------------------------------------------------------
def student_ranking():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    # List to store results metadata for sorting
    ranked_list = []

    for roll_no, student in students.items():
        marks = student["marks"]
        total, average, highest, lowest, grade, status = calculate_result(marks)
        ranked_list.append({
            "roll_no": roll_no,
            "name": student["name"],
            "average": average,
            "grade": grade
        })

    # Sort by average in descending order
    ranked_list.sort(key=lambda x: x["average"], reverse=True)

    print("\n===================== STUDENT RANKINGS ====================")
    print(f"{'Rank':8}{'Roll No':12}{'Name':20}{'Average':12}{'Grade'}")
    print("-" * 60)

    for index, record in enumerate(ranked_list, start=1):
        print(f"{index:<8}{record['roll_no']:12}{record['name']:20}{record['average']:<12.2f}{record['grade']}")

    print("=" * 60)


# ------------------------------------------------------------
# FUNCTION 11: Subject-Wise Performance Analysis & Topper
# ------------------------------------------------------------
def subject_analysis():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    print("\n======================= SUBJECT-WISE PERFORMANCE =======================")
    print(f"{'Subject':20}{'Average':12}{'Highest':12}{'Lowest':12}{'Topper(s)'}")
    print("-" * 76)

    # Loop through each subject by its index
    for i, subject in enumerate(SUBJECTS):
        subject_marks = [student["marks"][i] for student in students.values()]

        avg_mark = sum(subject_marks) / len(subject_marks)
        highest_mark = max(subject_marks)
        lowest_mark = min(subject_marks)

        # Find topper(s) for the current subject
        toppers = [student["name"] for student in students.values() if student["marks"][i] == highest_mark]
        topper_names = ", ".join(toppers)

        print(f"{subject:20}{avg_mark:<12.2f}{highest_mark:<12.2f}{lowest_mark:<12.2f}{topper_names}")

    print("=" * 76)

# ------------------------------------------------------------
# FUNCTION 12: Scholarship Eligibility
# ------------------------------------------------------------
def scholarship_eligibility():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    print("\n===================== SCHOLARSHIP ELIGIBILITY ====================")
    print(f"{'Roll No':12}{'Name':20}{'Average':12}{'Status'}")
    print("-" * 56)

    for roll_no, student in students.items():
        marks = student["marks"]
        total, average, highest, lowest, grade, status = calculate_result(marks)

        # Get indices of subjects
        python_idx = SUBJECTS.index("Python")
        math_idx = SUBJECTS.index("Mathematics")

        python_mark = marks[python_idx]
        math_mark = marks[math_idx]

        # Scholarship eligibility conditions
        is_eligible = (
            average >= 85 and
            math_mark >= 80 and
            python_mark >= 80 and
            status == "PASS"
        )

        eligibility = "ELIGIBLE" if is_eligible else "NOT ELIGIBLE"

        print(f"{roll_no:12}{student['name']:20}{average:<12.2f}{eligibility}")

    print("==================================================================")

# ------------------------------------------------------------
# FUNCTION 13: Re-Examination Management
# ------------------------------------------------------------
def re_examination():

    if len(students) == 0:
        print("\nNo student records available!")
        return

    print("\n================ STUDENTS ELIGIBLE FOR RE-EXAMINATION ================")
    print(f"{'Roll No':12}{'Name':20}{'Failed Subjects'}")
    print("-" * 60)

    failed_students = {}

    for roll_no, student in students.items():
        failed_subs = []
        for i, mark in enumerate(student["marks"]):
            if mark < 40:
                failed_subs.append((i, SUBJECTS[i]))

        if failed_subs:
            failed_students[roll_no] = failed_subs
            sub_names = ", ".join([sub[1] for sub in failed_subs])
            print(f"{roll_no:12}{student['name']:20}{sub_names}")

    print("======================================================================")

    if not failed_students:
        print("No students have failed in any subjects!")
        return

    roll_no = input("\nEnter Student Roll Number for re-examination mark updates: ").strip()

    if not roll_no:
        print("Roll number cannot be empty!")
        return

    if roll_no not in failed_students:
        print("Invalid Roll Number or Student is not eligible for re-examination!")
        return

    student = students[roll_no]
    print(f"\nUpdating marks for {student['name']} (Roll No: {roll_no})")

    for idx, sub_name in failed_students[roll_no]:
        while True:
            try:
                new_mark_input = input(f"Enter new marks for {sub_name} (0-100): ").strip()
                new_mark = float(new_mark_input)
                if 0 <= new_mark <= 100:
                    student["marks"][idx] = new_mark
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid numeric mark.")

    # Recalculate result
    total, average, highest, lowest, grade, status = calculate_result(student["marks"])

    print("\n========== UPDATED STUDENT RESULT ==========")
    print("Roll Number :", roll_no)
    print("Name        :", student["name"])
    print("\nSubject-wise Marks:")
    for i in range(len(SUBJECTS)):
        print(f"{SUBJECTS[i]:20} : {student['marks'][i]}")
    print("------------------------------------")
    print("Total Marks :", total, "/", len(SUBJECTS) * 100)
    print("Average     :", round(average, 2))
    print("Highest     :", highest)
    print("Lowest      :", lowest)
    print("Grade       :", grade)
    print("Result      :", status)
    print("============================================")

# ------------------------------------------------------------
# FUNCTION 14: Student Performance Comparison
# ------------------------------------------------------------

def student_comparison():
    if len(students) < 2:
        print("\nAt least two student records are required for comparison!")
        return

    roll_no1 = input("\nEnter Roll Number of the first student: ").strip()
    if not roll_no1:
        print("Roll number cannot be empty!")
        return
    if roll_no1 not in students:
        print("First student record not found!")
        return

    roll_no2 = input("Enter Roll Number of the second student: ").strip()
    if not roll_no2:
        print("Roll number cannot be empty!")
        return
    if roll_no2 not in students:
        print("Second student record not found!")
        return

    if roll_no1 == roll_no2:
        print("Cannot compare a student with themselves. Please enter different roll numbers!")
        return

    s1 = students[roll_no1]
    s2 = students[roll_no2]

    m1 = s1["marks"]
    m2 = s2["marks"]

    total1, avg1, max1, min1, grade1, status1 = calculate_result(m1)
    total2, avg2, max2, min2, grade2, status2 = calculate_result(m2)

    print(f"\n===================== PERFORMANCE COMPARISON =====================")
    print(f"{'Subject':20} | {s1['name'] + ' ('+roll_no1+')':20} | {s2['name'] + ' ('+roll_no2+')':20} | Higher Marks")
    print("-" * 80)

    for i in range(len(SUBJECTS)):
        mark1 = m1[i]
        mark2 = m2[i]
        if mark1 > mark2:
            higher = s1["name"]
        elif mark2 > mark1:
            higher = s2["name"]
        else:
            higher = "Tie"

        print(f"{SUBJECTS[i]:20} | {mark1:<20} | {mark2:<20} | {higher}")

    print("-" * 80)
    print(f"{'Overall Average':20} | {round(avg1, 2):<20} | {round(avg2, 2):<20} | {s1['name'] if avg1 > avg2 else (s2['name'] if avg2 > avg1 else 'Tie')}")
    print(f"{'Overall Grade':20} | {grade1:<20} | {grade2:<20} | -")
    print(f"{'Overall Status':20} | {status1:<20} | {status2:<20} | -")
    print("==================================================================")

    if avg1 > avg2:
        print(f"Summary: {s1['name']} ({roll_no1}) has a better overall performance than {s2['name']} ({roll_no2}).")
    elif avg2 > avg1:
        print(f"Summary: {s2['name']} ({roll_no2}) has a better overall performance than {s1['name']} ({roll_no1}).")
    else:
        print(f"Summary: Both {s1['name']} and {s2['name']} performed equally overall.")

# ------------------------------------------------------------
# FUNCTION 15: Attendance-Based Eligibility
# ------------------------------------------------------------
def attendance_eligibility():
    if len(students) == 0:
        print("\nNo student records available!")
        return

    print("\n===================== ATTENDANCE ELIGIBILITY ====================")
    print(f"{'Roll No':12}{'Name':20}{'Attendance':15}{'Eligibility Status'}")
    print("-" * 65)

    for roll_no, student in students.items():
        attendance = student.get("attendance", 0.0)
        status = "ELIGIBLE" if attendance >= 75.0 else "NOT ELIGIBLE"
        print(f"{roll_no:12}{student['name']:20}{str(attendance)+'%':15}{status}")

    print("=================================================================")

# ------------------------------------------------------------
# FUNCTION 16: Data Validation and Duplicate Prevention
# ------------------------------------------------------------
def display_validation_summary():
    print("\n================ SYSTEM DATA VALIDATION RULES ================")
    print("1. Roll numbers must not be empty or duplicates.")
    print("2. Student names must not be empty or contain ONLY numbers.")
    print("3. Subject Marks must accept only numerical values between 0 and 100.")
    print("4. Attendance percentages must strictly be between 0 and 100.")
    print("5. Searching for non-existent students handles gracefully without errors.")
    print("6. Invalid menu inputs maintain software runtime and execution continuity.")
    print("===============================================================")

# ------------------------------------------------------------
# FUNCTION 17:  Export Student Report
# ------------------------------------------------------------
def export_student_report():
    if len(students) == 0:
        print("\nNo student records available to export!")
        return

    filename = "student_results.csv"

    # Columns requested by user
    headers = [
        "Roll Number",
        "Student Name",
        "Python Marks",
        "Mathematics Marks",
        "English Marks",
        "Physics Marks",
        "Data Analytics Marks",
        "Total Marks",
        "Average",
        "Grade",
        "Result"
    ]

    try:
        with open(filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(headers)

            for roll_no, student in students.items():
                name = student["name"]
                marks = student["marks"]
                total, average, highest, lowest, grade, status = calculate_result(marks)

                row = [
                    roll_no,
                    name,
                    marks[0],
                    marks[1],
                    marks[2],
                    marks[3],
                    marks[4],
                    total,
                    round(average, 2),
                    grade,
                    status
                ]
                writer.writerow(row)

        print(f"\nSuccessfully generated '{filename}' containing {len(students)} records!")
        print("Downloading file to your machine...")
        files.download(filename)
    except Exception as e:
        print(f"An error occurred while exporting the report: {e}")


# ------------------------------------------------------------
# MAIN PROGRAM: Menu-driven application
# ------------------------------------------------------------

def main():

    while True:

        print("\n")
        print("=======================================")
        print("       STUDENT GRADE CALCULATOR")
        print("=======================================")

        print("1. Add Student")
        print("2. Display Student Result")
        print("3. Display All Students")
        print("4. Class Performance Analysis")
        print("5. Find Class Topper")
        print("6. Delete Student")
        print("7. Update Student Marks")
        print("8. Student Ranking")
        print("9. Subject-Wise Performance Analysis")
        print("10. Scholarship Eligibility")
        print("11. Re-Examination Management")
        print("12. Compare Two Students")
        print("13. Attendance Eligibility")
        print("14. View System Validation Rules")
        print("15. Export Student Report")
        print("16. Exit")

        print("=======================================")
        choice = input("Enter your choice (1-16): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            display_student()
        elif choice == "3":
            display_all_students()
        elif choice == "4":
            class_analysis()
        elif choice == "5":
            find_topper()
        elif choice == "6":
            delete_student()
        elif choice == "7":
            update_marks()
        elif choice == "8":
            student_ranking()
        elif choice == "9":
            subject_analysis()
        elif choice == "10":
            scholarship_eligibility()
        elif choice == "11":
            re_examination()
        elif choice == "12":
            student_comparison()
        elif choice == "13":
            attendance_eligibility()
        elif choice == "14":
            display_validation_summary()
        elif choice == "15":
            export_student_report()
        elif choice == "16":
            print("\nThank you for using Student Grade Calculator!")
            break
        else:
            print("\nInvalid choice! Please select a valid menu option between 1 and 16.")


# Start the application
main()
