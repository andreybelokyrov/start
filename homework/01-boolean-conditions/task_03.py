height = int(input("Рост, см: "))
age = int(input("Возраст: "))
adult = input("Со взрослым (да/нет): ")

print("Можно на аттракцион:", height >= 120 and (age >= 10 or adult == "да"))
