# Переменные и правила именования

user_name = "Alex"
age = 45
print(user_name, age)   # Alex 45 — print() разделяет значения пробелом

age = 5
print(age)              # 5 — присвоили переменной новое значение

user_age = 34           # Слова можно разделять подчёркиванием
variant2 = 100          # Цифра допустима после первого символа

# 2variant = 100        # SyntaxError — имя начинается с цифры
# user-name = "Alex"    # SyntaxError — дефис воспринимается как минус
# for = 10              # SyntaxError — for является ключевым словом

# Типы данных и функция type()

print(type(23))         # <class 'int'> — целое число
print(type(3.14))       # <class 'float'> — дробное число
print(type("23"))       # <class 'str'> — значение в кавычках является строкой
print(type(True))       # <class 'bool'> — логическое значение True или False

# Операции и преобразование типов

print(5 + 5)                  # 10 — сложение чисел
print("5" + "5")              # 55 — соединение строк
print("hee" * 2)              # heehee — повторение строки
# print("5" + 5)              # TypeError — нельзя сложить строку и число

print(int("25") + 6)          # 31 — преобразовали строку в целое число
print(float("4.3") * 4)       # 17.2 — преобразовали строку в дробное число
print(str(100) + "%")         # 100% — преобразовали число в строку
print(bool(0), bool(5))       # False True
print(bool(""), bool("0"))    # False True — строка "0" содержит символ

# Ввод input() и вывод print()

city = input("Из какого ты города? ")  # Ввод: Бишкек
print("Твой город:", city)             # Твой город: Бишкек

count = int(input("Введи число: "))    # Ввод: 45
print(count + 34)                      # 79

# Форматирование с помощью f-строк

student = "Georg"
course = 1
score = 4.5

print(f"Студент {student}, курс {course}, средний балл {score}.")
# Студент Georg, курс 1, средний балл 4.5.

print(f"Следующий курс — {course + 1}.")  # Следующий курс — 2.