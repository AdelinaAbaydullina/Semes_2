import time
import random

class FenwickTree:

    def __init__(self, size):
        self.size = size
        self.tree = [0] * (size + 1)
        self.array = [0] * (size + 1)

    # Добавления элемента
    def update(self, index, value):

        operations = 0

        delta = value - self.array[index]
        self.array[index] = value
        while index <= self.size:
            self.tree[index] += delta
            index += index & (-index)
            operations += 1

        return operations

    # Префиксная сумма
    def query(self, index):

        sum_val = 0
        operations = 0

        while index > 0:
            sum_val += self.tree[index]
            index -= index & (-index)
            operations += 1

        return sum_val, operations

    # Получения значения по индексу
    def get_value(self, index):

        if 1 <= index <= self.size:
            sum1, ops1 = self.query(index)
            sum2, ops2 = self.query(index - 1)
            value = sum1 - sum2

            return value, ops1 + ops2

        return 0, 0

    # Поиск элемента по значению
    def search_by_value(self, value):

        found_indices = []

        operations = 0

        for i in range(1, self.size + 1):
            current_value, ops = self.get_value(i)
            operations += ops
            if current_value == value:
                found_indices.append(i)

        return found_indices, operations

    # Удаление элемента
    def remove(self, index):

        if 1 <= index <= self.size:
            operations = self.update(index, 0)
            return operations

        return 0

# =========================================================
# СОЗДАНИЕ МАССИВА ИЗ 10000 СЛУЧАЙНЫХ ЧИСЕЛ
# =========================================================

array_size = 10000

data = [random.randint(1, 100) for _ in range(array_size)]

# Создание дерева Фенвика
fenwick = FenwickTree(array_size)


# Добавление элементов
insert_times = []
insert_operations = []

print("Добавление элементов...")

for i, value in enumerate(data, start=1):
    start_time = time.perf_counter()
    operations = fenwick.update(i, value)
    end_time = time.perf_counter()
    insert_times.append(end_time - start_time)
    insert_operations.append(operations)

# Поиск 100 случайных элементов

search_values = random.sample(data, 100)

search_times = []
search_operations = []

print("Поиск элементов...")

for value in search_values:
    start_time = time.perf_counter()
    found_indices, operations = fenwick.search_by_value(value)
    end_time = time.perf_counter()
    search_times.append(end_time - start_time)
    search_operations.append(operations)

# Удаление 1000 случайных элементов

remove_indices = random.sample(range(1, array_size + 1), 1000)

remove_times = []
remove_operations = []

print("Удаление элементов...")

for index in remove_indices:
    start_time = time.perf_counter()
    operations = fenwick.remove(index)
    end_time = time.perf_counter()
    remove_times.append(end_time - start_time)
    remove_operations.append(operations)

# Средние значение
avg_insert_time = sum(insert_times) / len(insert_times)

avg_insert_operations = (
    sum(insert_operations) / len(insert_operations)
)

avg_search_time = sum(search_times) / len(search_times)

avg_search_operations = (
    sum(search_operations) / len(search_operations)
)

avg_remove_time = sum(remove_times) / len(remove_times)

avg_remove_operations = (
    sum(remove_operations) / len(remove_operations)
)


# Результаты
print("\n" + "=" * 60)
print("РЕЗУЛЬТАТЫ АНАЛИЗА")
print("=" * 60)

print(
    f"Среднее время добавления: "
    f"{avg_insert_time * 1_000_000:.2f} мкс | "
    f"Операций: {avg_insert_operations:.2f}"
)

print(
    f"Среднее время поиска:     "
    f"{avg_search_time * 1_000_000:.2f} мкс | "
    f"Операций: {avg_search_operations:.2f}"
)

print(
    f"Среднее время удаления:   "
    f"{avg_remove_time * 1_000_000:.2f} мкс | "
    f"Операций: {avg_remove_operations:.2f}"
)

print("=" * 60)

print("\nДОПОЛНИТЕЛЬНАЯ СТАТИСТИКА")

print(f"Всего добавлено элементов: {len(insert_times)}")
print(f"Всего выполнено поисков:   {len(search_times)}")
print(f"Всего удалено элементов:   {len(remove_times)}")

# =========================================================
# ОЦЕНКА СЛОЖНОСТИ АЛГОРИТМОВ
# =========================================================

print("\n" + "-" * 50)
print("ОЦЕНКА СЛОЖНОСТИ АЛГОРИТМОВ")
print("-" * 50)

print("Добавление (update): O(log n)")
print("Доказательство:")
print("Количество итераций ограничено количеством битов в индексе.")
print("В каждой итерации индекс увеличивается")
print("на младший установленный бит.")

print()

print("Поиск (search_by_value): O(n log n)")
print("Доказательство:")
print("Выполняется перебор всех n элементов.")
print("Для каждого элемента выполняется query за O(log n).")
print("Итоговая сложность: O(n log n).")

print()

print("Удаление (remove): O(log n)")
print("Доказательство:")
print("Удаление выполняется через update(index, 0).")
print("Операция update работает за O(log n).")