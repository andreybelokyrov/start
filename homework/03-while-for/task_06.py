total = 0
count = 0

while True:
    grade = int(input("Оценка (0 — конец): "))
    if grade == 0:
        break
    total += grade
    count += 1

if count == 0:
    print("Оценок нет")
else:
    print(f"Средний балл: {total / count:.2f}")
