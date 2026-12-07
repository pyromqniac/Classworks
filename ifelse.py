# Арифметические операторы

print(7 + 2)     # 9 — сложение
print(7 - 2)     # 5 — вычитание
print(7 * 2)     # 14 — умножение
print(7 / 2)     # 3.5 — обычное деление
print(6 / 2)     # 3.0 — оператор / возвращает float
print(7 // 2)    # 3 — деление с округлением вниз
print(7 % 2)     # 1 — остаток от деления
print(7 ** 2)    # 49 — возведение в степень

print(-7 // 2)   # -4 — округление вниз от -3.5
print(-7 % 2)    # 1 — потому что -7 = (-4) * 2 + 1
print(5 + 2.0)   # 7.0 — результат типа float

# Сокращённое присваивание

x = 10           # x равно 10
x += 5           # x равно 15, то же самое, что x = x + 5
x -= 3           # x равно 12
x *= 2           # x равно 24
x //= 5          # x равно 4
x %= 3           # x равно 1
x += 2           # x равно 3
x **= 2          # x равно 9
x /= 2           # x равно 4.5
print(x)         # 4.5

# Встроенные функции

print(abs(-23))          # 23 — модуль числа
print(round(3.14159, 2)) # 3.14 — округление до двух знаков
print(round(3.14159))    # 3 — округление до целого
print(round(2.5))        # 2 — ровно посередине округляет к чётному
print(round(3.5))        # 4 — по тому же правилу
print(max(3, 17, 34))    # 34 — наибольшее значение
print(min(3, 17, 34))    # 3 — наименьшее значение

# Приоритет операций

print(2 + 3 * 4)       # 14 — сначала умножение
print((2 + 3) * 4)     # 20 — сначала скобки
print(20 / 4 * 5)      # 25.0 — деление и умножение слева направо
print(10 - 4 - 2)      # 4 — вычитание слева направо
print(2 ** 3 ** 2)     # 512 — степени справа налево, 2 ** (3 ** 2)
print((2 ** 3) ** 2)   # 64 — скобки меняют порядок
print(-2 ** 2)         # -4 — сначала степень, затем знак минус

# Операторы сравнения

a = 10
b = 20

print(a == b)     # False — не равно
print(a != b)     # True  — равно
print(a > b)      # False — больше
print(a < b)      # True  — меньше
print(a >= b)     # False — больше или равно
print(a <= b)     # True  — меньше или равно

# print(10 < "20")   # TypeError — число и строку нельзя сравнить через <
print(0.1 + 0.2 == 0.3)              # False — погрешность float
print(abs(0.1 + 0.2 - 0.3) < 1e-9)   # True — разница меньше 0.000000001

# Логические операторы

age = 20
has_pass = True

print(age >= 18 and has_pass)   # True — оба условия истинны
print(age < 14 and has_pass)    # False — одно условие ложно
print(age < 14 or has_pass)     # True — хотя бы одно условие истинно
print(not (age >= 18))         # False — not меняет True на False

# приоритет and склоняется на false
# приоритет or склоняется на true
# приоритет not меняет значение на противоположное

# Порядок выполнения логических операторов — not, затем and, затем or.
print(True or False and False)     # True
print((True or False) and False)   # False

# Условия if, elif, else

age = 20

if age == 18:
    print(1)           # При age = 18 выведет 1
elif age > 18:
    print(2)           # При age = 20 выведет 2
else:
    print("Ошибка")    # При age = 15 выведет Ошибка

if age < 18:
    print("Младше 18") # При age = 20 вывода нет

# Вложенные условия

age = 15
name = "Greg"

if age > 18:
    if name == "Alex":
        print("Hello Alex")  # При age = 20 и name = "Alex" → Hello Alex
    else:
        print("Bye")         # При age = 20 и name = "Greg" → Bye
elif age < 18:
    if name == "Greg":
        print("Hello Greg")  # При age = 15 и name = "Greg" → Hello Greg
    else:
        print("Bye")         # При age = 15 и name = "Alex" → Bye
else:
    print("Error")           # При age = 18 → Error 