queue = []
print("Введите имена участников по одному (пустая строка для завершения ввода): ")

while True:
    try:
        name = input()
        if not name:
            break
        queue.append(name)
    except EOFError:
        break


alexandra_index = queue.index("Александра")
levon_index = queue.index("Левон")
people_between = levon_index - alexandra_index - 1

print(people_between)

