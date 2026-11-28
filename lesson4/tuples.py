# Создание кортежа и индексы

point = (10, 24)

print(point[0], point[1])   # 10 24 — первый и второй элементы
print(point[-1])            # 24 — последний элемент
print(len(point))          # 2 — количество элементов
print(point[:1])            # (10,) — срез с одним элементом

# point[0] = 15             # TypeError — элемент кортежа нельзя заменить

# Кортеж из одного элемента

t1 = (5)
t2 = (5,)
empty = ()

print(type(t1))   # <class 'int'> — скобки вокруг числа
print(type(t2))   # <class 'tuple'> — запятая создаёт кортеж
print(len(empty)) # 0 — длина пустого кортежа

# Распаковка кортежа

student = ("deniz", 19, "cs-3")
name, age, group = student   # Каждый элемент попадает в свою переменную

print(name, age, group)      # deniz 19 cs-3

updated = (name, 20, group)  # Создаём новый кортеж с возрастом 20
print(updated)              # ('deniz', 20, 'cs-3')
print(student)              # ('deniz', 19, 'cs-3')

# Поиск и преобразование

numbers = (3, 1, 4, 1, 5)

print(numbers.count(1))  # 2 — сколько раз встречается число 1
print(numbers.index(1))  # 1 — индекс первого вхождения числа 1
print(4 in numbers)      # True — число 4 есть в кортеже

print(tuple([1, 2, 3]))  # (1, 2, 3) — список преобразован в кортеж
print(list((1, 2, 3)))   # [1, 2, 3] — кортеж преобразован в список