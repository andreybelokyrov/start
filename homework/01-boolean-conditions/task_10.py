attendance = int(input("Посещаемость, %: "))
labs = int(input("Сдано лабораторных: "))
debt = int(input("Долг по оплате, руб.: "))

ok_att = attendance >= 75
ok_labs = labs >= 8
no_debt = debt == 0

print("Посещаемость:", ok_att)
print("Лабораторные:", ok_labs)
print("Нет долга:", no_debt)
print("Допущен:", ok_att and ok_labs and no_debt)
