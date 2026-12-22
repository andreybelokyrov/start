n = int(input("Количество строк: "))

for _ in range(n):
    s = input("Строка: ")
    start = s[0:5]
    end = s[6:11]
    room = s[12:]
    print(f"{room}: начало {start}, конец {end}")
