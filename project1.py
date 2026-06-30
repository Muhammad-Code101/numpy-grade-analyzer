import numpy as np

arr = np.random.randint(50, 100, (10, 5))
print(arr)

student_total = np.sum(arr, axis=1)
student_avgs = np.mean(arr, axis=1)

subject_highest = np.max(arr, axis=0)
subject_lowest = np.min(arr, axis=0)
subject_avg = np.mean(arr, axis=0)

def get_grade(avg):
    if avg >= 90: return "A"
    elif avg >= 80: return "B"
    elif avg >= 70: return "C"
    elif avg >= 60: return "D"
    elif avg >= 50: return "E"
    else: return "F"

print("Student's Grade Analysis")
print("=" * 30)

for i in range(10):
    grade = get_grade(student_avgs[i])
    print(f"Student {i+1}: , Total: {student_total[i]} , Average: {student_avgs[i]} , Grade: {grade}")

print("\nSubject Analysis")
print("=" * 30)

for i in range(5):
    print(f"Subject {i+1}: , High: {subject_highest[i]} , Low: {subject_lowest[i]} , Average: {subject_avg[i]}")

top = np.argmax(student_avgs)
weak = np.argmin(student_avgs)

print(f"\nTop student: Student {top+1} ({student_avgs[top]:.1f} avg)")
print(f"Weak student: Student {weak+1} ({student_avgs[weak]:.1f} avg)")