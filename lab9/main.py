
import math


# Функция для анализа записи, принимает уровни шума и заданный порог
def analyze(levels, threshold):

    # Запоминаем первое значение, чтобы потом сравнивать с остальными
    minimum = levels[0]
    maximum = levels[0]

    # Переменная для общей суммы относительных уровней
    total_q = 0

    # Счётчик громких секунд
    loud_count = 0

    # Здесь будем хранить номера первой и последней громких секунд
    first_loud = None
    last_loud = None

    # Переменные для подсчёта текущего громкого фрагмента
    current_start = None
    current_length = 0
    current_q = 0

    # Переменные для самого длинного фрагмента
    best_start = None
    best_end = None
    best_length = 0
    best_q = 0

    # Проходим по всем значениям от начала записи до конца
    for i in range(len(levels)):

        # Берём уровень шума с текущим номером
        level = levels[i]

        # Переводим децибелы в относительный уровень
        q = 10 ** (level / 10)

        # Добавляем значение к общей сумме
        total_q += q

        # Проверяем, не меньше ли текущее значение минимума
        if level < minimum:
            minimum = level

        # Проверяем, не больше ли текущее значение максимума
        if level > maximum:
            maximum = level

        # Если уровень равен порогу или выше, считаем секунду громкой
        if level >= threshold:

            # Увеличиваем количество громких секунд
            loud_count += 1

            # Запоминаем номер последней громкой секунды
            last_loud = i

            # Если это первая громкая секунда, сохраняем её номер
            if first_loud is None:
                first_loud = i

            # Если фрагмент только начался, запоминаем его начало
            if current_length == 0:
                current_start = i

            # Увеличиваем длину текущего фрагмента
            current_length += 1

            # Добавляем уровень к сумме текущего фрагмента
            current_q += q

        else:
            # Тихая секунда означает, что громкий фрагмент закончился

            # Сравниваем его длину с самым длинным найденным фрагментом
            if current_length > best_length:

                # Если текущий фрагмент длиннее, сохраняем его данные
                best_length = current_length
                best_start = current_start
                best_end = i - 1
                best_q = current_q

            # Обнуляем счётчики, чтобы начать поиск нового фрагмента
            current_length = 0
            current_q = 0

    # После цикла проверяем последний фрагмент.
    # Он мог закончиться вместе с записью, поэтому проверяем его отдельно
    if current_length > best_length:
        best_length = current_length
        best_start = current_start
        best_end = len(levels) - 1
        best_q = current_q

    # Вычисляем эквивалентный уровень всей записи
    # Для этого делим сумму относительных уровней на количество секунд
    equivalent = 10 * math.log10(total_q / len(levels))

    # Если громкий фрагмент найден, рассчитываем его уровень
    if best_length > 0:
        fragment_eq = 10 * math.log10(best_q / best_length)

    # Если громких секунд не было, уровень фрагмента не определён
    else:
        fragment_eq = None

    # Возвращаем все найденные значения из функции
    return (
        minimum, maximum, equivalent,
        loud_count, first_loud, last_loud,
        best_start, best_end, fragment_eq
    )


# Основная часть программы
def main():

    # Считываем порог громкости
    threshold = float(input())

    # Считываем уровни шума и преобразуем их в числа
    levels = list(map(float, input().split()))

    # Если запись пустая, выводим сообщение и заканчиваем работу
    if len(levels) == 0:
        print("Нет записи")
        return

    # Передаём данные в функцию для анализа
    result = analyze(levels, threshold)

    # Записываем полученные результаты в отдельные переменные
    minimum, maximum, equivalent = result[0], result[1], result[2]

    loud_count, first_loud, last_loud = result[3], result[4], result[5]

    best_start, best_end, fragment_eq = result[6], result[7], result[8]

    # Выводим минимальный и максимальный уровни шума
    print(f"Уровень: от {minimum:.1f} до {maximum:.1f} дБ")

    # Выводим эквивалентный уровень всей записи
    print(f"Эквивалентный уровень записи: {equivalent:.1f} дБ")

    # Выводим общее количество громких секунд
    print(f"Громких секунд: {loud_count}")

    # Проверяем, были ли вообще громкие секунды
    if loud_count == 0:

        # Если их нет, вместо номеров выводим "нет"
        print("Первая громкая секунда: нет")
        print("Последняя громкая секунда: нет")
        print("Самый длинный фрагмент: нет")
        print("Эквивалентный уровень фрагмента: нет")

    else:
        # Если громкие секунды есть, выводим их номера
        print(f"Первая громкая секунда: {first_loud}")
        print(f"Последняя громкая секунда: {last_loud}")

        # Выводим начало и конец самого длинного фрагмента
        print(f"Самый длинный фрагмент: {best_start}-{best_end}")

        # Выводим эквивалентный уровень этого фрагмента
        print(f"Эквивалентный уровень фрагмента: {fragment_eq:.1f} дБ")


# Запускаем основную функцию программы
if __name__ == "__main__":
    main()
