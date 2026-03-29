import unittest
def factorial(n: int):
    if n < 0:
        raise ValueError("Факториал отрицательного числа не определен")
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

class TestFactorial(unittest.TestCase):

    def test_factorial_zero(self):
        self.assertEqual(factorial(0), 1, "Тест 1 не пройден: Факториал 0 должен быть 1")

    def test_factorial_one(self):
        self.assertEqual(factorial(1), 1, "Тест 2 не пройден: Факториал 1 должен быть 1")

    def test_factorial_five(self):
        self.assertEqual(factorial(5), 120, "Тест 3 не пройден: Факториал 5 должен быть 120")

    def test_factorial_ten(self):
        self.assertEqual(factorial(10), 3628800, "Тест 4 не пройден: Факториал 10 должен быть 3628800")

    def test_factorial_negative(self):
        with self.assertRaises(ValueError, msg="Тест 5 не пройден: Ожидался ValueError для -1"):
            factorial(-1)

if __name__ == '__main__':
    unittest.main()