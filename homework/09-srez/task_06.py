days = input("Тренировки: ")
every_other = slice(None, None, 2)
backwards = slice(None, None, -1)

print("Через день:", days[every_other])
print("С конца:", days[backwards])
