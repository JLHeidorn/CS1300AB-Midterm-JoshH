# Grade Book Manager

assignments = ["Quiz 1", "Homework 1", "Lab 1", "Quiz 2", "Homework 2"]
scores = [85, 92, 78, 88, 95]

print("=== GRADE BOOK ===")
for i in range(len(assignments)):
    print(f"{i+1}. {assignments[i]} - {scores[i]}")
print("==================")

# Find highest and lowest
highest = scores[0]
lowest = scores[0]
hi_index = 0
lo_index = 0

for i in range(len(scores)):
    if scores[i] > highest:
        highest = scores[i]
        hi_index = i
    if scores[i] < lowest:
        lowest = scores[i]
        lo_index = i

print(f"Highest: {assignments[hi_index]} ({highest})")
print(f"Lowest: {assignments[lo_index]} ({lowest})")

# Calculate average
total = 0
for s in scores:
    total += s

avg = total / len(scores)
print(f"Average: {avg:.2f}")

# Letter grades
for i in range(len(scores)):
    s = scores[i]

    if s >= 90:
        grade = "A"
    elif s >= 80:
        grade = "B"
    elif s >= 70:
        grade = "C"
    elif s >= 60:
        grade = "D"
    else:
        grade = "F"

    print(assignments[i], "-", s, grade)

# Append new assignment
assignments.append("Lab 2")
scores.append(90)

# Remove Quiz 1
index = assignments.index("Quiz 1")
assignments.pop(index)
scores.pop(index)

# Pop last assignment
removed_assign = assignments.pop()
removed_score = scores.pop()

print("Removed:", removed_assign, removed_score)

print("Final grade book:")
for i in range(len(assignments)):
    print(assignments[i], "-", scores[i])

print("Length:", len(assignments))