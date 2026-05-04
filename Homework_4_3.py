import timeit
import random
import string

# 1. Сортування вставками (Insertion Sort)
def insertion_sort(lst):
    for i in range(1, len(lst)):
        key = lst[i]
        j = i - 1
        while j >= 0 and key < lst[j]:
            lst[j + 1] = lst[j]
            j -= 1
        lst[j + 1] = key
    return lst

# 2. Сортування злиттям (Merge Sort)
def merge_sort(lst):
    if len(lst) <= 1:
        return lst
    
    mid = len(lst) // 2
    left_half = merge_sort(lst[:mid])
    right_half = merge_sort(lst[mid:])
    
    return merge(left_half, right_half)


def merge(left, right):
    merged = []
    left_index = 0
    right_index = 0
    
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
            
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])

    return merged


# 3. Сортування Timsort
def timsort(lst):
    return sorted(lst)

# вимірюємо час
def measure_time(func, data, repeats=5):
    times = timeit.repeat(lambda: func(data.copy()), number=3, repeat=repeats)
    return min(times) / 3 * 1000


# Генерація випадкового слова
def random_word(min_len=3, max_len=10):
    length = random.randint(min_len, max_len)
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))


# Генерація наборів чисел
def generate_numbers(size, mode):
    if mode == "random":
        return [random.randint(0, size * 10) for _ in range(size)]
    elif mode == "sorted":
        return list(range(size))
    elif mode == "reversed":
        return list(range(size, 0, -1))
    elif mode == "almost_sorted":
        data = list(range(size))
        for _ in range(max(1, size // 10)):
            i, j = random.randint(0, size - 1), random.randint(0, size - 1)
            data[i], data[j] = data[j], data[i]
        return data
    elif mode == "duplicates":
        return [random.randint(0, 10) for _ in range(size)]
    

# Генерація наборів слів
def generate_words(size, mode):
    if mode == "random":
        return [random_word() for _ in range(size)]
    elif mode == "sorted":
        return sorted(random_word() for _ in range(size))
    elif mode == "reversed":
        return sorted((random_word() for _ in range(size)), reverse=True)
    elif mode == "almost_sorted":
        data = sorted(random_word() for _ in range(size))
        for _ in range(max(1, size // 10)):
            i, j = random.randint(0, size - 1), random.randint(0, size - 1)
            data[i], data[j] = data[j], data[i]
        return data
    elif mode == "duplicates":
        base_words = [random_word() for _ in range(20)]
        return [random.choice(base_words) for _ in range(size)]


# Тестування одного набору
def test_dataset(data, size):
        
    t_insertion = measure_time(insertion_sort, data)
    print(f"  Insertion Sort:   {t_insertion:.4f} мс")

    t_merge = measure_time(merge_sort, data)
    print(f"  Merge Sort:       {t_merge:.4f} мс")

    t_timsort = measure_time(timsort, data)
    print(f"  Timsort:          {t_timsort:.4f} мс")

    return t_insertion, t_merge, t_timsort


# Основний benchmark
def benchmark():
    sizes_numbers = [100, 1000, 10000]
    sizes_words = [100, 1000, 5000]

    modes = [
        "random",
        "sorted",
        "reversed",
        "almost_sorted",
        "duplicates"
    ]

    results = {}

    print("\n********** Числові данні **********")

    for mode in modes:
        print(f"\nТип набору даних: {mode}")

        for size in sizes_numbers:
            print(f"\nРозмір масиву: {size}")

            data = generate_numbers(size, mode)
            results[("numbers", mode, size)] = test_dataset(data, size)

    print("\n********** Набори слів **********")

    for mode in modes:
        print(f"\nТип набору даних: {mode}")

        for size in sizes_words:
            print(f"\nКількість слів: {size}")

            data = generate_words(size, mode)
            results[("words", mode, size)] = test_dataset(data, size)

    return results


if __name__ == "__main__":
    benchmark()