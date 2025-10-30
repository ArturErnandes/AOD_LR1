import sys
import time
import random
from colorama import Fore, init


init(autoreset=True)
file = "Москва_2021"


def timer(func):
    def time_counter(array, from_file = False):
        print(f"\nИсходный файл с массивом: {Fore.LIGHTBLUE_EX}{file}.txt") if from_file else print(f"\nИсходный сгенерированный массив: {Fore.LIGHTBLUE_EX}{array}")

        start = time.perf_counter()
        sort, iterations = func(array)
        end = time.perf_counter()

        if from_file:
            save_file(sort, name := f"{file}_{func.__name__}.txt")
            print(f"Файл с отсортированным массивом: {Fore.LIGHTBLUE_EX}{name}")
        else:
            print(f"Отсортированный сгенерированный массив: {Fore.LIGHTBLUE_EX}{sort}")

        print(f"{Fore.WHITE}Время сортировки: {Fore.LIGHTBLUE_EX}{end - start:.5f}{Fore.WHITE} секунд")
        print(f"{Fore.WHITE}Количество итераций: {Fore.LIGHTBLUE_EX}{iterations}")

        return sort
    return time_counter


def save_file(array, name):
    with open(name, 'w') as f:
        for num in array:
            f.write(f"{num}\n")


def load_array():
    with open(f"{file}.txt", "r") as f:
        return [int(line) for line in f]


def generate_array(n):
    if n < 2:
        print(Fore.LIGHTRED_EX + "Введите число больше 1")
        sys.exit()
    array = [random.randint(1, 1000) for _ in range(n)]
    array[random.randint(0, n - 2)] = array[n-1]
    return array


@timer
def bubble_sort(array):
    iterations = 0
    n = len(array)
    for i in range(n):
        for j in range(n - 1 - i):
            iterations += 1
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
    return array, iterations


def quick_sort(array, first=0, last=None, iterations=0):
    if last is None:
        last = len(array) - 1
    if first >= last:
        return array, iterations

    median = (first + last) // 2
    array[first], array[median] = array[median], array[first]
    index = first
    contrindex = last
    h = 1
    condition = True

    while index != contrindex:
        iterations += 1
        if (array[index] > array[contrindex]) == condition:
            array[index], array[contrindex] = array[contrindex], array[index]
            index, contrindex = contrindex, index
            h = -h
            condition = not condition
        else:
            contrindex -= h

    base = index

    if first < base - 1:
        array, iterations = quick_sort(array, first, base - 1, iterations)
    if base + 1 < last:
        array, iterations = quick_sort(array, base + 1, last, iterations)
    return array, iterations


@timer
def quick_sort_run(array):
    return quick_sort(array)


@timer
def choose_sort(array):
    iterations = 0
    j = 0
    n = len(array)
    while j < n - 1:
        mini_index = j
        for i in range (j + 1, n):
            iterations += 1
            if array[i] < array[mini_index]:
                mini_index = i

        array[j], array[mini_index] = array[mini_index], array[j]
        j += 1
    return array, iterations


def main():
    sys.setrecursionlimit(32000)

    generated_array = generate_array(int(input("Введите число элементов для генерации массива: ")))
    file_array = load_array()

    print(f"\n\n{Fore.GREEN}Сортировка выбором")
    choose_sort(generated_array.copy())
    choose_sort(file_array, from_file=True)

    print(f"\n\n{Fore.GREEN}Быстрая сортировка")
    quick_sort_run(generated_array.copy())
    quick_sort_run(file_array, from_file=True)

    print(f"\n\n{Fore.GREEN}Пузырьковая сортировка")
    bubble_sort(generated_array.copy())
    bubble_sort(file_array, from_file=True)


if __name__ == "__main__":
    main()