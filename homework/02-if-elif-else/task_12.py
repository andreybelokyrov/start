sub = input("Подписка есть (да/нет): ")
minutes = int(input("Длительность поездки, мин: "))

if sub == "да":
    if minutes <= 30:
        print("Поездка входит в подписку")
    else:
        print(f"К оплате: {(minutes - 30) * 5} руб.")
else:
    print(f"К оплате: {50 + minutes * 8} руб.")
