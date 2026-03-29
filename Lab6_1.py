def average_num(list_num: list) -> float | str:

    temp_list = list_num[:]
    for ind, el in enumerate(temp_list):
        if not isinstance(el, int | float):
            try:
                temp_list[ind] = int(el)
            except (ValueError, TypeError):
                try:
                    temp_list[ind] = float(el)
                except (ValueError, TypeError):
                    return "Bad request"
    if not temp_list:
        return 0.0
    return round(sum(temp_list) / len(temp_list), 2)

print("Запуск тестов для average_num")

print("Тест 1: Базовый случай с целыми числами")
assert average_num([1, 1]) == 1.0

print("Тест 2: Базовый случай с числами с плавающей точкой")
assert average_num([2.5, 3.5]) == 3.0

print("Тест 3: Смешанный список (целые и float)")
assert average_num([0, 1.0, 2, 3.0, 4]) == 2.0

print("Тест 4: Строки, преобразуемые в числа")
assert average_num(["1", "2", "3"]) == 2.0

print("Тест 5: Строки, преобразуемые в числа, с разными типами")
assert average_num(["0.1", 0.2, "0.3"]) == 0.2

print("Тест 6: Некорректные входные данные")
assert average_num([1, 2, "ZZZ"]) == "Bad request"

print("Тест 7: Особые случаи")
assert average_num([]) == 0.0

print("Все тесты пройдены успешно")