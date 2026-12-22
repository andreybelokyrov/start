for attempt in range(1, 6):
    guess = int(input("Ваша догадка: "))
    if guess == 37:
        print("Угадано с попытки", attempt)
        break
    elif guess < 37:
        print("Больше")
    else:
        print("Меньше")
else:
    print("Попытки закончились")
