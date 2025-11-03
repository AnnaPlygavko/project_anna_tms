import pytest

# 1. Программа получает на вход число. Реализовать
# функцию, которая определяет, является ли это число простым
# (делится только на единицу и на само себя).
# Написать модульное автотестирование с учетом граничных значений и классов эквивалентности 5 тестов


# Проверяемая функция
def is_prime(n):
    if not isinstance(n, int):
        raise TypeError("Число должно быть целым")
    """Проверяем, является ли число простым"""
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    # Проверяем делители от 3 до корня из n
    for i in range(3, int(n**0.5) + 1, 2):  # - начинается с 3 и заканчивается корнем из n
        if n % i == 0:  # n % i == 0 проверяет, делится ли n на i без остатка
            return False  # Если нашли делитель - число не простое
    return True  # Если не нашли делитель - число простое


# Фикстуры
@pytest.fixture
def prime_number():
    return 13


@pytest.fixture
def one():
    return 1


@pytest.fixture
def negative_number():
    return -7


@pytest.fixture
def zero():
    return 0


@pytest.fixture
def non_prime_number():
    return 9


@pytest.fixture
def non_integer_values():
    return [3.5, "abc"]


# Тесты
def test_prime_number(prime_number):
    """Проверка простого числа"""
    assert is_prime(prime_number) is True


def test_one(one):
    """1 не является простым числом"""
    assert is_prime(one) is False


def test_negative_number(negative_number):
    """Отрицательное число не может быть простым"""
    assert is_prime(negative_number) is False


def test_zero(zero):
    """0 не является простым числом"""
    assert is_prime(zero) is False


def test_non_prime_number(non_prime_number):
    """Проверка составного числа"""
    assert is_prime(non_prime_number) is False


def test_non_integer_values():
    """Проверка нецелых значений - должно вызывать TypeError"""
    with pytest.raises(TypeError):  # специальная конструкция pytest, которая ожидает ошибку.
        is_prime(3.5)
    with pytest.raises(TypeError):
        is_prime("abc")


# pytest ./test/test_homework19.py
