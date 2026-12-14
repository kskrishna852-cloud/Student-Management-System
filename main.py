from datetime import date
import json
import os

FILE_NAME = "students.json"




def save_data():
    with open(FILE_NAME, "w") as file:
        json.dump(Student, file, indent=4)




if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        Student = json.load(file)
else:
    Student = {}



for student_id, details in Student.items():

    if "Current class" in details:
        details["Current Class"] = details.pop("Current class")

    if "Previous Records" not in details:
        details["Previous Records"] = []

    if "Marks" not in details:
        details["Marks"] = None

    if "Stream" not in details:
        details["Stream"] = None

save_data()


def get_academic_year():

    today = date.today()

    if today.month >= 4:
        start_year = today.year
    else:
        start_year = today.year - 1

    return f"{start_year}-{str(start_year + 1)[-2:]}"

def get_integer(message):

    while True:

        try:
            value = int(input(message))
            return value

        except ValueError:
            print("Invalid Input! Please Enter a Number.")

def get_float(message):

    while True:

        try:
            value = float(input(message))
            return value

        except ValueError:
            print("Invalid Input! Please Enter a Valid Number.")

def get_positive_number(message):

    while True:

        try:
            value = float(input(message))

            if value > 0:
                return value

            else:
                print("Number must be greater than zero!")

        except ValueError:
            print("Please Enter a Valid Number!")


while True:

    print("\n------- STUDENT MANAGEMENT -------")
    print("1. Add Student")
    print("2. View Student")
    print("3. Add / Update Marks")
    print("4. Check Result")
    print("5. Previous Academic Records")
    print("6. Promote Student")
    print("7. Student Ranking")
    print("8. Update Student Details")
    print("9. Delete Student")
    print("10. Search Student")
    print("11. Class-wise Student List")
    print("12. Mark Attendance")
    print("13. View Attendance")
    print("14. Set Student Fees")
    print("15. Pay Student Fees")
    print("16. View Fee Details")
    print("17. Subject-wise Performance")
    print("18. Class-wise Topper List")
    print("19. Generate Student Report Card")
    print("20. Backup Student Data")
    print("21. Restore Student Data")
    print("22. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        student_id = input("Enter Student ID: ")

        if student_id in Student:
            print("Student ID already exists!")

        else:

            name = input("Enter Student Name: ")
            father_name = input("Enter Father Name: ")
            classes = int(input("Enter Current Class: "))
            admission_year = int(input("Enter Admission Year: "))

            if classes < 1 or classes > 12:
                print("Invalid Class!")
                continue

            academic_year = get_academic_year()

            Student[student_id] = {

                "Name": name,
                "Father Name": father_name,
                "Current Class": classes,
                "Admission Year": admission_year,
                "Academic Year": academic_year,
                "Stream": None,
                "Marks": None,
                "Previous Records": []

            }

            save_data()

            print("Student Successfully Added!")
            print("Data Saved Successfully!")


    elif choice == "2":

        if not Student:
            print("No Student Found!")

        else:

            for student_id, details in Student.items():

                print("\n------------------------")
                print("Student ID:", student_id)
                print("Name:", details["Name"])
                print("Father Name:", details["Father Name"])
                print("Current Class:", details["Current Class"])
                print("Admission Year:", details["Admission Year"])
                print("Academic Year:", details["Academic Year"])


    elif choice == "3":

        student_id = input("Enter Student ID: ")

        if student_id not in Student:
            print("Student Not Found!")
            continue

        details = Student[student_id]
        classes = details["Current Class"]

        subjects = {}

        print("\nStudent Name:", details["Name"])
        print("Current Class:", classes)

        if classes <= 10:

            subject_list = [
                "Maths",
                "Science",
                "Social Science",
                "Sanskrit",
                "Hindi",
                "English"
            ]

        else:

            print("\n1. Science")
            print("2. Biology")
            print("3. Arts")
            print("4. Commerce")

            stream_choice = input("Select Stream: ")

            if stream_choice == "1":

                stream = "Science"

                subject_list = [
                    "Hindi", "English", "Physics",
                    "Chemistry", "Maths"
                ]

            elif stream_choice == "2":

                stream = "Biology"

                subject_list = [
                    "Hindi", "English", "Physics",
                    "Chemistry", "Biology"
                ]

            elif stream_choice == "3":

                stream = "Arts"

                subject_list = [
                    "Hindi", "English", "History",
                    "Political Science", "Economics"
                ]

            elif stream_choice == "4":

                stream = "Commerce"

                subject_list = [
                    "Hindi", "English", "Accountancy",
                    "Business Studies", "Economics"
                ]

            else:
                print("Invalid Stream!")
                continue

            details["Stream"] = stream

        valid_marks = True

        print("\nEnter Marks (0-100)")

        for subject in subject_list:

            marks = int(input(f"Enter {subject} Marks: "))

            if marks < 0 or marks > 100:
                print("Invalid Marks!")
                valid_marks = False
                break

            subjects[subject] = marks

        if not valid_marks:
            continue

        total = sum(subjects.values())

        maximum_marks = len(subjects) * 100

        percentage = (total / maximum_marks) * 100

        if all(mark >= 33 for mark in subjects.values()):
            status = "PASS"
        else:
            status = "FAIL"

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 50:
            grade = "D"
        elif percentage >= 33:
            grade = "E"
        else:
            grade = "F"

        details["Marks"] = {

            "Subjects": subjects,
            "Total": total,
            "Maximum Marks": maximum_marks,
            "Percentage": round(percentage, 2),
            "Grade": grade,
            "Status": status,
            "Academic Year": details["Academic Year"]

        }

        save_data()

        print("\nMarks Successfully Saved!")


    elif choice == "4":

        student_id = input("Enter Student ID: ")

        if student_id not in Student:
            print("Student Not Found!")
            continue

        details = Student[student_id]
        result = details.get("Marks")

        if not result:
            print("Result Not Available!")
            continue

        print("\n------- STUDENT RESULT -------")

        print("Name:", details["Name"])
        print("Class:", details["Current Class"])

        for subject, marks in result["Subjects"].items():
            print(subject, ":", marks)

        print("Total:", result["Total"])
        print("Percentage:", result["Percentage"], "%")
        print("Grade:", result["Grade"])
        print("Status:", result["Status"])



    elif choice == "5":

        student_id = input("Enter Student ID: ")

        if student_id not in Student:
            print("Student Not Found!")
            continue

        details = Student[student_id]

        records = details["Previous Records"]

        if not records:
            print("No Previous Records Found!")

        else:

            print("\n------- PREVIOUS ACADEMIC RECORDS -------")

            print("Student Name:", details["Name"])
            print("Student ID:", student_id)

            for record in records:

                print("\n------------------------")

                print("Academic Year:", record["Academic Year"])
                print("Class:", record["Class"])
                print("Total:", record["Total"])
                print("Percentage:", record["Percentage"], "%")
                print("Grade:", record["Grade"])
                print("Status:", record["Status"])


    elif choice == "6":

        student_id = input("Enter Student ID: ")

        if student_id not in Student:
            print("Student Not Found!")
            continue

        details = Student[student_id]

        result = details.get("Marks")

        if not result:
            print("First Add Student Marks!")
            continue

        if result["Status"] != "PASS":
            print("Student cannot be promoted without passing!")
            continue

        if details["Current Class"] >= 12:
            print("Student has completed Class 12!")
            continue

        confirm = input(
            "Are you sure you want to promote this student? (yes/no): "
        )

        if confirm.lower() != "yes":
            print("Promotion Cancelled!")
            continue


        previous_record = {

            "Academic Year": result["Academic Year"],
            "Class": details["Current Class"],
            "Stream": details.get("Stream"),
            "Subjects": result["Subjects"],
            "Total": result["Total"],
            "Percentage": result["Percentage"],
            "Grade": result["Grade"],
            "Status": result["Status"]

        }

        details["Previous Records"].append(previous_record)


        details["Current Class"] += 1

        details["Academic Year"] = get_academic_year()

        details["Marks"] = None

        details["Stream"] = None

        save_data()

        print("\nStudent Promoted Successfully!")
        print("Previous Record Saved Successfully!")
        print("New Class:", details["Current Class"])
        print("New Academic Year:", details["Academic Year"])


    elif choice == "7":

        classes = int(input("Enter Class for Ranking: "))

        ranking = []

        for student_id, details in Student.items():

            if details["Current Class"] == classes:

                result = details.get("Marks")

                if result and result["Status"] == "PASS":

                    ranking.append({
                        "Student ID": student_id,
                        "Name": details["Name"],
                        "Percentage": result["Percentage"]
                    })


        ranking.sort(
            key=lambda x: x["Percentage"],
            reverse=True
        )

        if not ranking:

            print("No Ranking Available!")

        else:

            print("\n------- CLASS RANKING -------")

            previous_percentage = None
            rank = 0

            for index, student in enumerate(ranking):

                percentage = student["Percentage"]

                if percentage != previous_percentage:
                    rank = index + 1

                print("\nRank:", rank)
                print("Student ID:", student["Student ID"])
                print("Name:", student["Name"])
                print("Percentage:", percentage, "%")

                previous_percentage = percentage
    elif choice == "8":

        student_id = input("Enter Student ID: ")

        if student_id in Student:

            print("\nStudent Found!")

            print("1. Update Name")
            print("2. Update Father Name")
            print("3. Update Current Class")

            update_choice = input("Enter your choice: ")

            if update_choice == "1":

                new_name = input("Enter New Name: ")
                Student[student_id]["Name"] = new_name

                save_data()
                print("Name Updated Successfully!")

            elif update_choice == "2":

                new_father_name = input("Enter New Father Name: ")
                Student[student_id]["Father Name"] = new_father_name

                save_data()
                print("Father Name Updated Successfully!")

            elif update_choice == "3":

                new_class = int(input("Enter New Class: "))

                if 1 <= new_class <= 12:

                    Student[student_id]["Current Class"] = new_class

                    save_data()
                    print("Class Updated Successfully!")

                else:
                    print("Invalid Class!")

            else:
                print("Invalid Choice!")

        else:
            print("Student Not Found!")     
    elif choice == "9":

        student_id = input("Enter Student ID: ")

        if student_id in Student:

            print("\nStudent Found!")
            print("Student Name:", Student[student_id]["Name"])
            print("Student ID:", student_id)

            confirm = input("Are you sure you want to delete this student? (yes/no): ")

            if confirm.lower() == "yes":

                del Student[student_id]

                save_data()

                print("Student Deleted Successfully!")

            else:
                print("Delete Operation Cancelled!")

        else:
            print("Student Not Found!")     

    elif choice == "10":

        student_id = input("Enter Student ID: ")

        if student_id in Student:

            details = Student[student_id]

            print("\n------- STUDENT DETAILS -------")

            print("Student ID:", student_id)
            print("Name:", details["Name"])
            print("Father Name:", details["Father Name"])
            print("Current Class:", details["Current Class"])
            print("Admission Year:", details["Admission Year"])
            print("Academic Year:", details["Academic Year"])

            print("Stream:", details.get("Stream"))

            if details.get("Marks"):
                print("Percentage:", details["Marks"]["Percentage"], "%")
                print("Grade:", details["Marks"]["Grade"])
                print("Status:", details["Marks"]["Status"])
            else:
                print("Result: Not Available")

            print("-------------------------------")

        else:
            print("Student Not Found!")      

    elif choice == "11":

        classes = int(input("Enter Class: "))

        found = False

        print("\n------- CLASS STUDENT LIST -------")

        for student_id, details in Student.items():

            if details["Current Class"] == classes:

                found = True

                print("\nStudent ID:", student_id)
                print("Name:", details["Name"])
                print("Father Name:", details["Father Name"])
                print("Current Class:", details["Current Class"])

        if not found:
            print("No Students Found in this Class!")

        print("----------------------------------")    

    elif choice == "12":

        student_id = input("Enter Student ID: ")

        if student_id in Student:

            from datetime import date

            today = str(date.today())

            if "Attendance" not in Student[student_id]:
                Student[student_id]["Attendance"] = {}

            if today in Student[student_id]["Attendance"]:
                print("Attendance Already Marked Today!")

            else:
                status = input("Enter Attendance (P/A): ").upper()

                if status == "P" or status == "A":

                    Student[student_id]["Attendance"][today] = status

                    save_data()

                    print("Attendance Marked Successfully!")

                else:
                    print("Invalid Attendance! Enter P or A.")

        else:
            print("Student Not Found!")

    elif choice == "13":

        student_id = input("Enter Student ID: ")

        if student_id in Student:

            attendance = Student[student_id].get("Attendance", {})

            print("\n------- ATTENDANCE RECORD -------")

            if attendance:

                for attendance_date, status in attendance.items():

                    print(attendance_date, ":", status)

                total = len(attendance)
                present = list(attendance.values()).count("P")
                absent = list(attendance.values()).count("A")

                percentage = (present / total) * 100

                print("\nTotal Classes:", total)
                print("Present:", present)
                print("Absent:", absent)
                print("Attendance:", round(percentage, 2), "%")

            else:
                print("No Attendance Records Found!")

        else:
            print("Student Not Found!")

    elif choice == "14":

        student_id = input("Enter Student ID: ")

        if student_id in Student:

            total_fees = float(input("Enter Total Fees: "))

            if total_fees > 0:

                Student[student_id]["Fees"] = {
                    "Total Fees": total_fees,
                    "Paid Fees": 0,
                    "Pending Fees": total_fees,
                    "Payment History": []
                }

                save_data()

                print("Student Fees Set Successfully!")

            else:
                print("Invalid Fees Amount!")

        else:
            print("Student Not Found!")

    elif choice == "15":

        student_id = input("Enter Student ID: ")

        if student_id in Student:

            if "Fees" in Student[student_id]:

                fees = Student[student_id]["Fees"]

                amount = float(input("Enter Payment Amount: "))

                if 0 < amount <= fees["Pending Fees"]:

                    fees["Paid Fees"] += amount
                    fees["Pending Fees"] -= amount

                    fees["Payment History"].append({
                        "Amount": amount,
                        "Date": str(date.today())
                    })

                    save_data()

                    print("Payment Successful!")

                else:
                    print("Invalid Payment Amount!")

            else:
                print("Fees Not Set Yet!")

        else:
            print("Student Not Found!")

    elif choice == "16":

        student_id = input("Enter Student ID: ")

        if student_id in Student:

            fees = Student[student_id].get("Fees")

            if fees:

                print("\n------- FEE DETAILS -------")

                print("Student Name:", Student[student_id]["Name"])
                print("Total Fees:", fees["Total Fees"])
                print("Paid Fees:", fees["Paid Fees"])
                print("Pending Fees:", fees["Pending Fees"])

                print("\nPayment History:")

                for payment in fees["Payment History"]:
                    print(
                        "Amount:", payment["Amount"],
                        "| Date:", payment["Date"]
                    )

            else:
                print("Fees Not Set Yet!")

        else:
            print("Student Not Found!")

    elif choice == "17":

        student_id = input("Enter Student ID: ")

        if student_id in Student:

            marks = Student[student_id].get("Marks")

            if marks:

                subjects = marks["Subjects"]

                print("\n------ SUBJECT-WISE PERFORMANCE ------")
                print("Student Name:", Student[student_id]["Name"])

                for subject, score in subjects.items():

                    if score >= 90:
                        performance = "Excellent"

                    elif score >= 75:
                        performance = "Very Good"

                    elif score >= 60:
                        performance = "Good"

                    elif score >= 33:
                        performance = "Average"

                    else:
                        performance = "Needs Improvement"

                    print("\nSubject:", subject)
                    print("Marks:", score)
                    print("Performance:", performance)

                print("--------------------------------------")

            else:
                print("Marks Not Available!")

        else:
            print("Student Not Found!")  

    elif choice == "18":

        classes = int(input("Enter Class: "))

        toppers = []

        for student_id, details in Student.items():

            if details["Current Class"] == classes:

                result = details.get("Marks")

                if result and result["Status"] == "PASS":

                    toppers.append({
                        "Student ID": student_id,
                        "Name": details["Name"],
                        "Percentage": result["Percentage"]
                    })

        toppers.sort(
            key=lambda x: x["Percentage"],
            reverse=True
        )

        print("\n------- TOP 3 STUDENTS -------")

        if not toppers:
            print("No Topper Available!")

        else:

            for index, student in enumerate(toppers[:3], start=1):

                print("\nRank:", index)
                print("Student ID:", student["Student ID"])
                print("Name:", student["Name"])
                print("Percentage:", student["Percentage"], "%")

        print("------------------------------")  

    elif choice == "19":

        student_id = input("Enter Student ID: ")

        if student_id in Student:

            details = Student[student_id]
            marks = details.get("Marks")

            if marks:

                report = []

                report.append("========== STUDENT REPORT CARD ==========")
                report.append("Student ID: " + student_id)
                report.append("Student Name: " + details["Name"])
                report.append("Father Name: " + details["Father Name"])
                report.append("Class: " + str(details["Current Class"]))
                report.append("Academic Year: " + details["Academic Year"])

                report.append("\n--------------- SUBJECTS ----------------")

                for subject, score in marks["Subjects"].items():

                    report.append(f"{subject}: {score}")

                report.append("\n--------------- RESULT ------------------")
                report.append("Total Marks: " + str(marks["Total"]))
                report.append("Percentage: " + str(marks["Percentage"]) + "%")
                report.append("Grade: " + marks["Grade"])
                report.append("Status: " + marks["Status"])

                report.append("\nGenerated Date: " + str(date.today()))
                report.append("==========================================")

                report_text = "\n".join(report)

                os.makedirs("Reports", exist_ok=True)

                file_name = os.path.join(
                    "Reports",
                    f"Report_Card_{student_id}.txt"
                )

                with open(file_name, "w", encoding="utf-8") as file:
                    file.write(report_text)

                print("\nReport Card Generated Successfully!")
                print("File Location:", file_name)

            else:
                print("Student Marks Not Available!")

        else:
            print("Student Not Found!")    

    elif choice == "20":

        if os.path.exists(FILE_NAME):

            backup_folder = "Backup"

            os.makedirs(backup_folder, exist_ok=True)

            backup_file = os.path.join(
                backup_folder,
                "students_backup.json"
            )

            with open(FILE_NAME, "r") as source:
                data = source.read()

            with open(backup_file, "w") as backup:
                backup.write(data)

            print("Backup Created Successfully!")
            print("Backup Location:", backup_file)

        else:
            print("Student Data File Not Found!")

    elif choice == "21":

        backup_file = os.path.join(
            "Backup",
            "students_backup.json"
        )

        if os.path.exists(backup_file):

            confirm = input(
                "Restore backup? Current data will be replaced (yes/no): "
            )

            if confirm.lower() == "yes":

                with open(backup_file, "r") as file:
                    backup_data = json.load(file)

                if isinstance(backup_data, dict):

                    Student = backup_data

                    save_data()

                    print("Student Data Restored Successfully!")

                else:
                    print("Invalid Backup File!")

            else:
                print("Restore Cancelled!")

        else:
            print("Backup File Not Found!")

    elif choice == "22":

        print("Program Exit!")
        break

    else:
        print("Invalid Choice!")