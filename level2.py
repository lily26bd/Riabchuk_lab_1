
# Рябчук Лілія
# Лабораторна робота №1
# Варіант 4, рівень 2

month = int(input("Введіть номер місяця: "))

if month == 12 or month == 1 or month == 2:
    print("Winter")
elif month >= 3 and month <= 5:
    print("Spring")
elif month >= 6 and month <= 8:
    print("Summer")
elif month >= 9 and month <= 11:
    print("Autumn")
else:
    print("Некоректний номер місяця")
