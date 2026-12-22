scores = [int(input("Оценка: ")) for _ in range(5)]
middle = scores[1:-1]
print(f"Итоговая оценка: {sum(middle) / len(middle):.2f}")
