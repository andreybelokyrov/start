a = int(input("Балл за первый экзамен: "))
b = int(input("Балл за второй экзамен: "))
c = int(input("Балл за третий экзамен: "))

ex1 = a >= 40
ex2 = b >= 40
ex3 = c >= 40

print("Сдано экзаменов:", ex1 + ex2 + ex3)
print("Сессия закрыта:", ex1 and ex2 and ex3)
