# Запись в файл

file = open("text.txt", "w", encoding="utf-8")
file.write("alexin")  # В файл записано alexin
file.close()          # Скобки нужны, чтобы вызвать метод закрытия

# Чтение файла через with

with open("text.txt", "r", encoding="utf-8") as file:
    data = file.read()    # Читаем весь файл в одну строку
    print(data)          # alexin

print("close file")       # close file — к этому моменту файл уже закрыт

# Добавление текста в конец файла

with open("text.txt", "a", encoding="utf-8") as file:
    file.write("\nPython")  # Добавляем Python на новую строку

with open("text.txt", "r", encoding="utf-8") as file:
    print(file.readlines())  # ['alexin\n', 'Python'] — список строк файла

# Чтение по одной строке

with open("text.txt", "r", encoding="utf-8") as file:
    print(file.readline().strip())  # alexin — прочитали первую строку
    print(file.readline().strip())  # Python — прочитали вторую строку
    print(file.readline() == "")    # True — достигли конца файла