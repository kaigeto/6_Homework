def palindrome(text: str) -> bool:
    text = text.lower().replace(" ", "")
    return text == text[::-1]

print("Запуск тестов для is_palindrome")

print("Тест 1: Простой палиндром")
assert palindrome("шалаш") == True

print("Тест 2: Простой не-палиндром")
assert palindrome("дом") == False

print("Тест 3: Сложный палиндром")
assert palindrome("Коту скоро сорок суток") == True

print("Тест 4: Палиндром с цифрами")
assert palindrome("121") == True

print("Тест 5: Пустая строка")
assert palindrome("") == True

print("Тест 6: Строка из одного символа")
assert palindrome("z") == True

print("Все тесты для is_palindrome пройдены!")