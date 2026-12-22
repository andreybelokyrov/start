code = input("Код: ")
count = 0

for ch in code:
    if int(ch) > 6:
        count += 1

print("Цифр больше 6:", count)
