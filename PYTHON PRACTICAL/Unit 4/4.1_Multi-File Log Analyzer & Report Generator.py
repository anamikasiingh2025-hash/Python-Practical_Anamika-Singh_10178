
# Q4.1 Multi-File Log Analyzer and Report Generator

from datetime import datetime
from collections import Counter

# Step 1: Generate server.log file
logs = [
    "2026-12-19 09:00:00 INFO Server started successfully",
    "2026-12-19 09:05:00 INFO User login successful",
    "2026-12-19 09:10:00 WARNING High memory usage detected",
    "2026-12-19 09:15:00 ERROR Database connection failed",
    "2026-12-19 09:20:00 INFO Database connection restored",
    "2026-12-19 09:25:00 INFO User logout successful",
    "2026-12-19 09:30:00 WARNING CPU usage is high",
    "2026-12-19 09:35:00 ERROR File not found",
    "2026-12-19 09:40:00 INFO Server running normally",
    "2026-12-19 09:45:00 INFO Backup completed successfully",
    "2026-12-19 09:50:00 WARNING Disk space is low",
    "2026-12-19 09:55:00 ERROR Network connection failed",
    "2026-12-19 10:00:00 INFO Network connection restored",
    "2026-12-19 10:05:00 INFO User login successful",
    "2026-12-19 10:10:00 WARNING Slow response detected",
    "2026-12-19 10:15:00 ERROR Authentication failed",
    "2026-12-19 10:20:00 INFO Server running normally",
    "2026-12-19 10:25:00 INFO Backup completed successfully",
    "2026-12-19 10:30:00 WARNING Memory usage is high",
    "2026-12-19 10:35:00 ERROR Database connection failed",
    "2026-12-19 10:40:00 INFO Application started",
    "2026-12-19 10:45:00 INFO Application stopped",
    "2026-12-19 10:50:00 WARNING Disk space is low",
    "2026-12-19 10:55:00 ERROR Server shutdown unexpectedly"
]

with open("server.log", "w") as file:
    for log in logs:
        file.write(log + "\n")

print("Server log file created successfully!")


# Step 2: Read server.log file
with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()


# Step 3: Count lines, words and characters
total_lines = len(lines)
total_words = len(content.split())
total_characters = len(content)


# Step 4: Count severity levels
severity_count = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

for line in lines:
    for severity in severity_count:
        if severity in line:
            severity_count[severity] += 1


# Step 5: Find top 5 frequent words
words = []

for word in content.split():
    clean_word = word.strip(".,!?():").lower()
    words.append(clean_word)

word_frequency = Counter(words)
top_words = word_frequency.most_common(5)


# Step 6: Write report.txt file
with open("report.txt", "w") as report:

    report.write("========== SERVER LOG ANALYSIS REPORT ==========\n")
    report.write("Total Lines: " + str(total_lines) + "\n")
    report.write("Total Words: " + str(total_words) + "\n")
    report.write("Total Characters: " + str(total_characters) + "\n")

    report.write("\nSeverity Level Count:\n")

    for severity, count in severity_count.items():
        report.write(severity + ": " + str(count) + "\n")

    report.write("\nTop 5 Most Frequent Words:\n")

    for word, count in top_words:
        report.write(word + ": " + str(count) + "\n")

    report.write("\nReport Generated Successfully!\n")


# Step 7: Append timestamp to audit.txt
with open("audit.txt", "a") as audit:
    audit.write("Program executed at: " + str(datetime.now()) + "\n")


# Step 8: Display output
print("\n========== LOG ANALYSIS REPORT ==========")

print("Total Lines:", total_lines)
print("Total Words:", total_words)
print("Total Characters:", total_characters)

print("\nSeverity Count:")

for severity, count in severity_count.items():
    print(severity, ":", count)

print("\nTop 5 Frequent Words:")

for word, count in top_words:
    print(word, ":", count)

print("\nFiles Generated Successfully!")
print("1. server.log")
print("2. report.txt")
print("3. audit.txt")

print("\nLog Analysis Completed Successfully!")
