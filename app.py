
from flask import Flask, render_template, request, redirect, url_for, flash
import pandas as pd

from database import create_table, add_student, get_all_students, delete_student


app = Flask(__name__)
app.secret_key = "student_dashboard_secret_key"

# Create the database table
create_table()


# Calculate student grade
def calculate_grade(percentage):

    if percentage >= 90:
        return "A+"

    elif percentage >= 80:
        return "A"

    elif percentage >= 70:
        return "B"

    elif percentage >= 60:
        return "C"

    elif percentage >= 40:
        return "D"

    else:
        return "F"


# Convert database records into a Pandas DataFrame
def get_dataframe():

    students = get_all_students()

    data = [dict(student) for student in students]

    return pd.DataFrame(data)


# Dashboard page
@app.route("/")
def home():

    df = get_dataframe()

    total_students = len(df)

    if total_students > 0:

        average = round(df["percentage"].mean(), 2)
        highest = round(df["percentage"].max(), 2)

        subjects = [
            "english",
            "mathematics",
            "science",
            "computer",
            "social_science"
        ]

        subject_averages = {
            subject.replace("_", " ").title():
            round(df[subject].mean(), 2)
            for subject in subjects
        }

        grades = ["A+", "A", "B", "C", "D", "F"]

        grade_counts = {
            grade: int((df["grade"] == grade).sum())
            for grade in grades
        }

    else:

        average = 0
        highest = 0

        subject_averages = {
            "English": 0,
            "Mathematics": 0,
            "Science": 0,
            "Computer": 0,
            "Social Science": 0
        }

        grade_counts = {
            "A+": 0,
            "A": 0,
            "B": 0,
            "C": 0,
            "D": 0,
            "F": 0
        }

    chart_data = {
        "subjects": list(subject_averages.keys()),
        "averages": list(subject_averages.values()),
        "grades": list(grade_counts.keys()),
        "grade_counts": list(grade_counts.values())
    }

    return render_template(
        "index.html",
        total_students=total_students,
        average=average,
        highest=highest,
        chart_data=chart_data
    )


# Add student page
@app.route("/add-student", methods=["GET", "POST"])
def add_student_page():

    if request.method == "POST":

        try:

            student_name = request.form["student_name"].strip()
            roll_number = request.form["roll_number"].strip()

            subjects = [
                "english",
                "mathematics",
                "science",
                "computer",
                "social_science"
            ]

            if not student_name or not roll_number:
                raise ValueError("Please enter the student name and roll number.")

            marks = {}

            for subject in subjects:

                mark = int(request.form[subject])

                if mark < 0 or mark > 100:
                    raise ValueError("Marks must be between 0 and 100.")

                marks[subject] = mark

            total = sum(marks.values())

            percentage = round(total / 5, 2)

            grade = calculate_grade(percentage)

            student = {
                "student_name": student_name,
                "roll_number": roll_number,
                **marks,
                "total": total,
                "percentage": percentage,
                "grade": grade
            }

            add_student(student)

            flash("Student added successfully!", "success")

            return redirect(url_for("records"))

        except ValueError as error:

            flash(str(error), "danger")

        except Exception as error:

            if "UNIQUE constraint failed" in str(error):
                flash("This roll number already exists.", "danger")
            else:
                flash("Something went wrong. Please try again.", "danger")

    return render_template("add_student.html")


# Student records page
@app.route("/records")
def records():

    students = get_all_students()

    return render_template(
        "records.html",
        students=students
    )


# Delete student record
@app.route("/delete-student/<int:student_id>", methods=["POST"])
def delete_student_record(student_id):

    delete_student(student_id)

    flash("Student record deleted successfully.", "success")

    return redirect(url_for("records"))


# Performance analysis page
@app.route("/analysis")
def analysis():

    df = get_dataframe()

    subjects = [
        "english",
        "mathematics",
        "science",
        "computer",
        "social_science"
    ]

    subject_averages = {}

    if not df.empty:

        for subject in subjects:

            subject_averages[
                subject.replace("_", " ").title()
            ] = round(df[subject].mean(), 2)

        highest_subject = max(
            subject_averages,
            key=subject_averages.get
        )

        overall_average = round(df["percentage"].mean(), 2)

    else:

        subject_averages = {
            subject.replace("_", " ").title(): 0
            for subject in subjects
        }

        highest_subject = "No data available"
        overall_average = 0

    chart_data = {
        "subjects": list(subject_averages.keys()),
        "averages": list(subject_averages.values())
    }

    return render_template(
        "analysis.html",
        subject_averages=subject_averages,
        highest_subject=highest_subject,
        overall_average=overall_average,
        total_students=len(df),
        chart_data=chart_data
    )


if __name__ == "__main__":
    app.run(debug=True)
