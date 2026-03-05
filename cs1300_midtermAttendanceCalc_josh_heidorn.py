# Student Attendance Tracker

students = ["Maria", "James", "Priya", "Tom", "Lena", "Oscar"]
attended = [18, 12, 20, 15, 9, 17]

print("=== ATTENDANCE ROSTER ===")
for i in range(len(students)):
    percent = (attended[i] / 20) * 100
    print(f"{i+1}. {students[i]} - {attended[i]}/20 ({percent:.1f}%)")
print("=========================")

# Best and worst attendance
best = attended[0]
worst = attended[0]
best_i = 0
worst_i = 0

for i in range(len(attended)):
    if attended[i] > best:
        best = attended[i]
        best_i = i
    if attended[i] < worst:
        worst = attended[i]
        worst_i = i

print("Best attendance:", students[best_i], best)
print("Worst attendance:", students[worst_i], worst)

# Class average
total = 0
for a in attended:
    total += a

avg_percent = (total / len(attended)) / 20 * 100
print(f"Class average: {avg_percent:.1f}%")

# Attendance status
for i in range(len(students)):
    percent = (attended[i] / 20) * 100

    if percent >= 90:
        status = "Excellent"
    elif percent >= 75:
        status = "Good"
    elif percent >= 60:
        status = "At Risk"
    else:
        status = "Intervention Required"

    print(students[i], "-", status)

# Add Nina
students.append("Nina")
attended.append(16)

# Remove Lena
index = students.index("Lena")
students.pop(index)
attended.pop(index)

print("Updated roster length:", len(students))