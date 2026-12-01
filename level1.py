
# Рябчук Лілія
# Лабораторна робота №1
# Варіант 4, рівень 1

x1 = float(input("Введіть x1: "))
y1 = float(input("Введіть y1: "))
x2 = float(input("Введіть x2: "))
y2 = float(input("Введіть y2: "))
x3 = float(input("Введіть x3: "))
y3 = float(input("Введіть y3: "))
x4 = float(input("Введіть x4: "))
y4 = float(input("Введіть y4: "))

s = abs(x1*y2 + x2*y3 + x3*y4 + x4*y1
        - y1*x2 - y2*x3 - y3*x4 - y4*x1) / 2

print(f"Площа чотирикутника: {s:.3f}")
