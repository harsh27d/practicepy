#Student Performance analysis(case study)

import numpy as np

students = np.array(["Amit", "Parth", "Rahul", "Rohan", "Priya"])

marks = np.array([[80, 75, 90],
                  [95, 85, 90],
                  [60, 70, 65],
                  [25, 30, 35],
                  [85, 90, 95]])

# Display marks
print("Student Marks:")
print(marks)

# Total marks of each student
total = np.sum(marks, axis=1)
print("Total Marks:", total)

# Average marks of each student
avg = np.mean(marks, axis=1)
print("Average Marks:", avg)

# Subject-wise average
print("Subject Average:", np.mean(marks, axis=0))

# Highest and lowest marks
print("Highest Marks:", np.max(marks))
print("Lowest Marks:", np.min(marks))

# Subject-wise highest marks
print("Subject Highest:", np.max(marks, axis=0))

# Subject-wise lowest marks
print("Subject Lowest:", np.min(marks, axis=0))

# Find class topper
topper = np.argmax(total)
print("Topper:", students[topper])

# Pass and Fail (minimum 40 in each subject)
for i in range(len(students)):
    if np.min(marks[i]) >= 40:
        print(students[i], "Pass")
    else:
        print(students[i], "Fail")