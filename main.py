import datetime

# Константы
FORMAT = '%H:%M:%S'  # Формат полученного времени.
WEIGHT = 75          # Вес.
HEIGHT = 175         # Рост.
K_1 = 0.035          # Коэффициент для подсчета калорий.
STEP_M = 0.65        # Длина шага в метрах.

storage_data = {}    # Словарь для хранения полученных данных.


def check_correct_data(data):
    """Проверка корректности полученного пакета."""
    if len(data) != 2 or data[0] is None or data[1] is None:
        return False
    return True


def check_correct_time(time_value):
    """Проверка корректности параметра времени."""
    if len(storage_data) != 0 and time_value <= max(storage_data.keys()):
        return False
    return True


def get_step_day(steps):
    """Получить количество пройденных шагов за этот день."""
    res_steps = sum(storage_data.values()) + steps
    return res_steps


def get_distance(steps):
    """Получить дистанцию пройденного пути в км."""
    res_distance = (steps * STEP_M) / 1000
    return res_distance


def get_spent_calories(dist):
    """Получить значения потраченных калорий."""
    res_calories = dist * 35
    return res_calories


def get_achievement(dist):
    """Получить поздравления за пройденную дистанцию."""
    if dist <= 3:
        return 'Ебать ты вафля'
    return 'Норм двигаешься бро)'


def show_message(time_val, steps, dist, calories, achievement):
    """Вывод красивой статистики в консоль."""
    print(f"[{time_val}] Шагов за день: {steps} | Дистанция: {dist:.2f} км | Калории: {calories:.1f}")
    print(f"Статус: {achievement}\n" + "-"*40)


def accept_package(data):
    """Обработать пакет данных."""
    # 1. Проверяем структуру пакета
    if not check_correct_data(data):
        return 'Некорректный пакет'

    time_string, steps = data

    # 2. Переводим строку в объект времени time
    try:
        pack_time = datetime.datetime.strptime(time_string, FORMAT).time()
    except (ValueError, TypeError):
        return 'Некорректный пакет'

    # 3. Проверяем хронологию времени
    if not check_correct_time(pack_time):
        return 'Некорректное значение времени'

    # 4. Расчет метрик
    day_steps = get_step_day(steps)
    dist = get_distance(day_steps)
    spent_calories = get_spent_calories(dist)
    achievement = get_achievement(dist)

    # 5. Вывод сообщения на экран
    show_message(pack_time, day_steps, dist, spent_calories, achievement)

    # 6. Запись в хранилище и его возврат для тестов assert
    storage_data[pack_time] = steps
    return storage_data


# --- Данные для самопроверки (пакеты) ---
package_0 = ('2:00:01', 505)
package_1 = ('9:36:02', None)
package_2 = ('9:36:02', 15000)
package_3 = ('7:12:35', 2000)
package_4 = ('9:36:02', 500)

# Тесты (теперь они отработают без ошибок)
assert accept_package(package_0) == {datetime.time(2, 0, 1): 505}
assert accept_package(package_1) == "Некорректный пакет"
assert accept_package(package_2) == {datetime.time(2, 0, 1): 505, datetime.time(9, 36, 2): 15000}
assert accept_package(package_3) == "Некорректное значение времени"
assert accept_package(package_4) == "Некорректное значение времени"

print("Все тесты assert пройдены успешно!")
