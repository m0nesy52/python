import numpy as np

np.random.seed(42)

num_students = 22
subjects = ["Мат. анализ", "Программирование", "Физика", "Базы данных", "Английский язык"]
students = [f"Студент_{i+1:02d}" for i in range(num_students)]

grades = np.random.randint(3, 6, size=(num_students, len(subjects)))

student_means = np.mean(grades, axis=1)

max_mean = np.max(student_means)
min_mean = np.min(student_means)
best_students = [students[i] for i in np.where(student_means == max_mean)[0]]
worst_students = [students[i] for i in np.where(student_means == min_mean)[0]]

subject_means = np.mean(grades, axis=0)
easiest_idx = np.argmax(subject_means)
hardest_idx = np.argmin(subject_means)

total_fund = 50000.0
eligible_mask = np.all(grades >= 4, axis=1)
eligible_scores = np.where(eligible_mask, student_means, 0.0)

if np.sum(eligible_scores) > 0:
    scholarships = (eligible_scores / np.sum(eligible_scores)) * total_fund
else:
    scholarships = np.zeros(num_students)

print("Средний балл по предметам:")
for subj, mean in zip(subjects, subject_means):
    print(f"{subj}: {mean:.2f}")

print(f"\nСамый простой предмет: {subjects[easiest_idx]} ({subject_means[easiest_idx]:.2f})")
print(f"Самый сложный предмет: {subjects[hardest_idx]} ({subject_means[hardest_idx]:.2f})")

print(f"\nЛучшие студенты (ср. балл {max_mean:.2f}): {', '.join(best_students)}")
print(f"Худшие студенты (ср. балл {min_mean:.2f}): {', '.join(worst_students)}")

print("\nВедомость студентов и стипендий:")
for name, row, mean, stip in zip(students, grades, student_means, scholarships):
    print(f"{name} | Оценки: {row} | Ср. балл: {mean:.2f} | Стипендия: {stip:.2f} руб.")
