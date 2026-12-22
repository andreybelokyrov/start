boxes = [101, 102, 103]
n = int(input("Количество новых коробок: "))
new = []

for _ in range(n):
    new.append(int(input("Номер коробки: ")))

boxes.extend(new)
print(boxes)
