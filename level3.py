
# Рябчук Лілія
# Лабораторна робота №1
# Варіант 4, рівень 3

import random

number = random.randint(0, 9)

print("Гра «Вгадай число»")
print("Вгадайте число від 0 до 9.")
print("У вас є 3 спроби.")

for i in range(3):
    guess = int(input("Введіть число: "))

    if guess == number:
        print("Вітаю! Ви вгадали число!")
        break
    elif guess < number:
        print("Загадане число більше.")
    else:
        print("Загадане число менше.")

    print("Залишилось спроб:", 2 - i)
else:
    print("Ви програли.")
    print("Загадане число:", number)
