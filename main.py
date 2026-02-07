import random
import time
import tracemalloc


def benchmark(func):
    def wrapper(*args, **kwargs):
        tracemalloc.start()
        start_time = time.perf_counter()

        result = func(*args, **kwargs)

        end_time = time.perf_counter()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        print(f"Функция: {func.__name__}")
        print(f"Время выполнения: {end_time - start_time:.6f} секунд")
        print(f"Пиковая память: {peak / 1024:.2f} КБ")
        print("-" * 40)

        return result

    return wrapper


# 1
def bubble_sort(arr):
    """
    Реализация пузырьковой сортировки.
    Сложность: O(n²) в худшем и среднем случаях.
    """
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


@benchmark
def benchmark_bubble_sort(arr):
    return bubble_sort(arr.copy())


@benchmark
def benchmark_builtin_sort(arr):
    return sorted(arr.copy())


def task1():
    print("=" * 60)
    print("1. ПУЗЫРЬКОВАЯ СОРТИРОВКА vs ВСТРОЕННЫЙ sort()")

    # Демонстрация работы на маленьком массиве
    small_arr = [random.randint(0, 100) for _ in range(10)]
    print(f"Исходный массив (10 элементов): {small_arr}")

    arr_bubble = small_arr.copy()
    bubble_sort(arr_bubble)
    print(f"После пузырьковой сортировки: {arr_bubble}")

    arr_sort = small_arr.copy()
    arr_sort.sort()
    print(f"После встроенного sort(): {arr_sort}")

    # Бенчмарк на большом массиве
    print(f"\n{'=' * 40}")
    print("БЕНЧМАРК на 1000 элементов:")
    large_arr = [random.randint(0, 10000) for _ in range(1000)]

    print("\nПузырьковая сортировка:")
    benchmark_bubble_sort(large_arr)

    print("\nВстроенная сортировка:")
    benchmark_builtin_sort(large_arr)

    print("\nСравнение сложности:")
    print("Пузырьковая сортировка: O(n²)")
    print("Встроенный sort() (Timsort): O(n log n) в среднем")
    print("Вычислительная сложность пузырьковой сортировки выше.")
    print("=" * 60)


# 2
def generate_matrix(n):
    """Генерация квадратной матрицы NxN"""
    return [[random.randint(0, 50) for _ in range(n)] for _ in range(n)]


def shift_rows(matrix, k=1):
    """
    Циклический сдвиг строк матрицы.
    Сдвиг вниз на k позиций.
    """
    if not matrix:
        return matrix

    n = len(matrix)
    k = k % n
    if k == 0:
        return matrix

    return matrix[-k:] + matrix[:-k]


def task2():
    print("\n2. ЦИКЛИЧЕСКИЙ СДВИГ СТРОК МАТРИЦЫ")
    n = 5
    matrix = generate_matrix(n)

    print("Исходная матрица 5x5:")
    for row in matrix:
        print(row)

    shifted = shift_rows(matrix, 2)

    print("\nПосле циклического сдвига строк на 2 вниз:")
    for row in shifted:
        print(row)
    print("=" * 60)


# 3
def sort_columns(matrix):
    """
    Сортировка каждого столбца матрицы по возрастанию
    без использования встроенного sort().
    Используем пузырьковую сортировку для каждого столбца.
    """
    if not matrix:
        return matrix

    rows = len(matrix)
    cols = len(matrix[0])

    transposed = [[matrix[r][c] for r in range(rows)] for c in range(cols)]

    for col in range(cols):
        n = rows
        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                if transposed[col][j] > transposed[col][j + 1]:
                    transposed[col][j], transposed[col][j + 1] = transposed[col][j + 1], transposed[col][j]
                    swapped = True
            if not swapped:
                break

    result = [[transposed[c][r] for c in range(cols)] for r in range(rows)]
    return result


def task3():
    print("\n3. СОРТИРОВКА СТОЛБЦОВ МАТРИЦЫ")
    n = 4
    matrix = generate_matrix(n)

    print("Исходная матрица 4x4:")
    for row in matrix:
        print(row)

    sorted_matrix = sort_columns(matrix)

    print("\nПосле сортировки каждого столбца по возрастанию:")
    for row in sorted_matrix:
        print(row)
    print("=" * 60)


# 4
def max_by_linear_search(arr):
    """Поиск максимума методом перебора. Сложность: O(n)"""
    if not arr:
        return None
    max_val = arr[0]
    for num in arr[1:]:
        if num > max_val:
            max_val = num
    return max_val


def max_by_bubble_sort(arr):
    """
    Поиск максимума с использованием пузырьковой сортировки.
    Сортировка всего массива и взятие последнего элемента.
    """
    if not arr:
        return None
    sorted_arr = bubble_sort(arr.copy())
    return sorted_arr[-1]


@benchmark
def benchmark_max_linear(arr):
    return max_by_linear_search(arr)


@benchmark
def benchmark_max_bubble(arr):
    return max_by_bubble_sort(arr)


def task4():
    print("\n4. ПОИСК МАКСИМУМА: ВЫЧИСЛИТЕЛЬНЫЙ ЭКСПЕРИМЕНТ")

    # Демонстрация на маленьком массиве
    small_arr = [random.randint(0, 100) for _ in range(10)]
    print(f"Массив из 10 элементов: {small_arr}")

    print(f"\nЛинейный поиск максимума: {max_by_linear_search(small_arr)}")
    print(f"Поиск через пузырьковую сортировку: {max_by_bubble_sort(small_arr)}")

    # Бенчмарк на разных размерах
    sizes = [1000, 5000]

    for size in sizes:
        print(f"\n{'=' * 40}")
        print(f"БЕНЧМАРК для массива из {size} элементов:")
        print(f"{'=' * 40}")

        arr = [random.randint(0, 100000) for _ in range(size)]

        print("\nЛинейный поиск:")
        max_linear = benchmark_max_linear(arr.copy())
        print(f"Найденный максимум: {max_linear}")

        print("\nПоиск через пузырьковую сортировку:")
        max_bubble = benchmark_max_bubble(arr.copy())
        print(f"Найденный максимум: {max_bubble}")

        if max_linear == max_bubble:
            print(f"\n✓ Результаты совпадают: {max_linear}")
        else:
            print(f"\n✗ Ошибка! Результаты не совпадают")

    print("\n" + "=" * 60)
    print("ВЫВОД:")
    print("Линейный поиск значительно эффективнее для поиска максимума.")
    print("Сложность линейного поиска: O(n)")
    print("Сложность поиска через пузырьковую сортировку: O(n²)")
    print("Линейный поиск быстрее и использует меньше памяти.")
    print("=" * 60)


# Задача 1
task1()

# Задача 2
task2()

# Задача 3
task3()

# Задача 4
task4()
