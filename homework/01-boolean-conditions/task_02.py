age = int(input("Возраст: "))
discount = age < 18 or age >= 65

print("Льготный билет:", discount)
print("Полный билет:", not discount)
