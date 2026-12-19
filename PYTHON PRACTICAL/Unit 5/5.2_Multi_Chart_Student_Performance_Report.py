
import pandas as pd
import matplotlib.pyplot as plt

# Student data: 24 students and 5 subjects
data = {
    "Student": [
        "Aarav", "Aditi", "Rahul", "Priya", "Rohan", "Sneha",
        "Karan", "Ananya", "Arjun", "Neha", "Vikram", "Isha",
        "Aman", "Kavya", "Riya", "Aditya", "Simran", "Manish",
        "Pooja", "Varun", "Meera", "Yash", "Nisha", "Kabir"
    ],
    "Python": [
        85, 90, 72, 95, 65, 78, 88, 92, 55, 80, 70, 96,
        60, 84, 91, 75, 68, 82, 89, 73, 94, 58, 77, 86
    ],
    "DSA": [
        80, 88, 65, 92, 60, 75, 85, 90, 50, 78, 68, 94,
        55, 82, 89, 72, 63, 79, 86, 70, 91, 52, 74, 83
    ],
    "Mathematics": [
        90, 85, 70, 96, 62, 80, 87, 93, 58, 82, 72, 98,
        65, 86, 92, 78, 67, 84, 88, 75, 95, 60, 79, 89
    ],
    "Computer_Networks": [
        75, 92, 68, 90, 55, 82, 80, 95, 48, 76, 65, 93,
        58, 85, 88, 70, 62, 78, 84, 72, 90, 50, 74, 86
    ],
    "Java": [
        88, 86, 75, 94, 68, 79, 90, 91, 52, 84, 73, 97,
        62, 87, 93, 76, 69, 81, 90, 74, 96, 56, 78, 89
    ]
}

df = pd.DataFrame(data)

# List of subject columns
subjects = [
    "Python",
    "DSA",
    "Mathematics",
    "Computer_Networks",
    "Java"
]

# Calculate total marks out of 500
df["Total"] = df[subjects].sum(axis=1)

# Calculate overall percentage
df["Percentage"] = df["Total"] / len(subjects)

# Assign grades based on percentage
def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

# Display complete student report
print("========== STUDENT PERFORMANCE REPORT ==========")
print(df.to_string(index=False))

# Calculate average marks in each subject
subject_average = df[subjects].mean()

print("\n========== SUBJECT-WISE AVERAGE ==========")
print(subject_average)

# Grade distribution
grade_order = ["A", "B", "C", "D", "F"]
grade_count = df["Grade"].value_counts().reindex(
    grade_order, fill_value=0
)

print("\n========== GRADE DISTRIBUTION ==========")
print(grade_count)

# -----------------------------------------
# CHART 1: COLORED BAR CHART
# -----------------------------------------

plt.figure(figsize=(10, 6))

bars = plt.bar(
    subjects,
    subject_average,
    color=["skyblue", "orange", "lightgreen", "violet", "salmon"],
    label="Average Marks"
)

# Display values above each bar
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 1,
        f"{height:.2f}",
        ha="center"
    )

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

plt.savefig("subject_average_bar_chart.png", dpi=300)
plt.show()

# -----------------------------------------
# CHART 2: PIE CHART
# -----------------------------------------

plt.figure(figsize=(8, 8))

# Find the grade with the highest number of students
top_grade_index = grade_count.values.argmax()

# Explode the largest slice
explode = [0] * len(grade_order)
explode[top_grade_index] = 0.1

plt.pie(
    grade_count.values,
    labels=grade_order,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90,
    shadow=True
)

plt.title("Percentage Distribution of Student Grades")
plt.legend(grade_order, title="Grades")
plt.tight_layout()

plt.savefig("grade_distribution_pie_chart.png", dpi=300)
plt.show()

# -----------------------------------------
# CHART 3: HISTOGRAM
# -----------------------------------------

plt.figure(figsize=(9, 6))

plt.hist(
    df["Percentage"],
    bins=8,
    color="lightgreen",
    edgecolor="black",
    label="Number of Students"
)

plt.title("Distribution of Overall Student Percentages")
plt.xlabel("Overall Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

plt.savefig("student_percentage_histogram.png", dpi=300)
plt.show()

# Save student report as CSV
df.to_csv("student_performance_report.csv", index=False)

print("\nAll charts and student report saved successfully!")
print("1. subject_average_bar_chart.png")
print("2. grade_distribution_pie_chart.png")
print("3. student_percentage_histogram.png")
print("4. student_performance_report.csv")
