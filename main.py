# Импортируйте необходимые модули
import time
import datetime
import math

FORMAT = '%H:%M:%S' # Запишите формат полученного времени.
WEIGHT = 75  # Вес.
HEIGHT = 175  # Рост.
K_1 = 0.035  # Коэффициент для подсчета калорий.
STEP_M = 0.65  # Длина шага в метрах.

storage_data = {}  # Словарь для хранения полученных данных.


def check_correct_data(data):
    """Проверка корректности полученного пакета."""
    if len(data) != 2 or not data[0] or not data[1]:
        return False
    return True
    # Если длина пакета отлична от 2
    # или один из элементов пакета имеет пустое значение -
    # функция вернет False, иначе - True.


def check_correct_time(time):
    """Проверка корректности параметра времени."""
    if len(storage_data) != 0 and time <= max(storage_data.keys()):
        return False
    return True
    # Если словарь для хранения не пустой
    # и значение времени, полученное в аргументе,
    # меньше или равно самому большому значению ключа в словаре,
    # функция вернет False.
    # Иначе - True


def get_step_day(steps):
    """Получить количество пройденных шагов за этот день."""
    res_steps = sum(storage_data.values()) + steps
    return res_steps

    # Посчитайте все шаги, записанные в словарь storage_data,
    # прибавьте к ним значение из последнего пакета
    # и верните  эту сумму.


def get_distance(steps):
    """Получить дистанцию пройденного пути в км."""
    res_distance = (steps * STEP_M) / 1000
    return res_distance
    # Посчитайте дистанцию в километрах,
    # исходя из количества шагов и длины шага.


def get_spent_calories(dist):
    """Получить значения потраченных калорий."""
    res_calories = dist * 35
    return res_calories


def get_achievement(dist):
    """Получить поздравления за пройденную дистанцию."""
    if dist <= 3:
        return 'Ебать ты вафля'
    return 'Норм двигаешься бро)'


def show_massage(func, dist):
    print(func(dist))

def accept_package(data):
    """Обработать пакет данных."""

    if  check_correct_data(data) == False
        return 'Некорректный пакет'

    # Распакуйте полученные данные.
    pack_time = datetime.datetime.strptime(time_string, time_format).time()

    if  check_correct_time(time) == False
        return 'Некорректное значение времени'

    day_steps = int(get_step_day(steps)) # Запишите результат подсчёта пройденных шагов.
    dist = int(get_distance(steps)) # Запишите результат расчёта пройденной дистанции.
    spent_calories = int(get_spent_calories(dist)) # Запишите результат расчёта сожжённых калорий.
    achievement = get_achievement(dist) # Запишите выбранное мотивирующее сообщение.
    show_message(get_achievement(), dist)
    # Добавьте новый элемент в словарь storage_data.
    # Верните словарь storage_data.


# Данные для самопроверки.Не удаляйте их.
assert accept_package(package_0) == {time(2, 0, 1): 505}
assert accept_package(package_1) == "Некорректный пакет"
assert accept_package(package_2) == {time(2, 0, 1): 505, time(9, 36, 2): 15505}
assert accept_package(package_3) == "Некорректное значение времени"
assert accept_package(package_4) == "Некорректное значение времени"