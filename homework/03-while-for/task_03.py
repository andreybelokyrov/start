n = int(input("Натуральное число: "))
count = 0

while n > 0:
    n //= 10
    count += 1

print("Цифр:", count)
