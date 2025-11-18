from typing import List
from sorting_strategy import (
    SortingStrategy,
    BubbleSortStrategy,
    QuickSortStrategy,
    MergeSortStrategy
)
from search_strategy import (
    SearchStrategy,
    LinearSearchStrategy,
    BinarySearchStrategy,
    OptimizedSearchStrategy
)
from array_processor import ArrayProcessor


def print_separator():
    print("=" * 70)


def print_array(array: List[float], label: str = "Масив"):
    print(f"{label}: {array}")


def input_array() -> List[float]:
    print("\nВведіть елементи масиву через пробіл (наприклад: 5.5 3.2 8.1 1.0 9.7):")
    try:
        input_str = input("> ")
        numbers = [float(x) for x in input_str.split()]
        return numbers
    except ValueError:
        print("Помилка: введіть коректні числа!")
        return input_array()


def select_sorting_strategy() -> SortingStrategy:
    print("\n" + "=" * 70)
    print("ВИБІР СТРАТЕГІЇ СОРТУВАННЯ:")
    print("1. Bubble Sort (Сортування бульбашкою)")
    print("2. Quick Sort (Швидке сортування)")
    print("3. Merge Sort (Сортування злиттям)")
    
    while True:
        choice = input("\nОберіть стратегію (1-3): ").strip()
        if choice == "1":
            return BubbleSortStrategy()
        elif choice == "2":
            return QuickSortStrategy()
        elif choice == "3":
            return MergeSortStrategy()
        else:
            print("Невірний вибір! Введіть 1, 2 або 3.")


def select_search_strategy() -> SearchStrategy:
    print("\n" + "=" * 70)
    print("ВИБІР СТРАТЕГІЇ ПОШУКУ:")
    print("1. Linear Search (Лінійний пошук)")
    print("2. Binary Search (Бінарний пошук - для відсортованих масивів)")
    print("3. Optimized Search (Оптимізований пошук)")
    
    while True:
        choice = input("\nОберіть стратегію (1-3): ").strip()
        if choice == "1":
            return LinearSearchStrategy()
        elif choice == "2":
            return BinarySearchStrategy()
        elif choice == "3":
            return OptimizedSearchStrategy()
        else:
            print("Невірний вибір! Введіть 1, 2 або 3.")


def demonstrate_processing(processor: ArrayProcessor, array: List[float]):
    print_separator()
    print("ДЕМОНСТРАЦІЯ РОБОТИ СИСТЕМИ")
    print_separator()
    
    print(f"\nВикористовувана стратегія сортування: {processor.get_sorting_strategy_name()}")
    print(f"Використовувана стратегія пошуку: {processor.get_search_strategy_name()}")
    
    print_array(array, "\nПочатковий масив")
    
    min_val = processor.find_minimum(array)
    max_val = processor.find_maximum(array)
    
    print(f"\nМінімальне значення: {min_val}")
    print(f"Максимальне значення: {max_val}")
    
    sorted_array = processor.sort_array(array)
    print_array(sorted_array, "\nВідсортований масив")
    
    min_val_sorted = processor.find_minimum(sorted_array)
    max_val_sorted = processor.find_maximum(sorted_array)
    
    print(f"\nМінімальне значення (у відсортованому): {min_val_sorted}")
    print(f"Максимальне значення (у відсортованому): {max_val_sorted}")


def main():
    print_separator()
    print("СИСТЕМА ВИБОРУ СПОСОБІВ СОРТУВАННЯ ТА ПОШУКУ")
    print("Використовує шаблон проектування Strategy (Behavioral Pattern)")
    print_separator()
    
    array = input_array()
    
    if not array:
        print("Помилка: масив порожній!")
        return
    
    sorting_strategy = select_sorting_strategy()
    search_strategy = select_search_strategy()
    
    processor = ArrayProcessor(sorting_strategy, search_strategy)
    
    demonstrate_processing(processor, array)
    
    print_separator()
    while True:
        change = input("\nЧи хочете змінити стратегії та повторити? (так/ні): ").strip().lower()
        if change in ["так", "yes", "y", "т"]:
            new_sorting = select_sorting_strategy()
            new_search = select_search_strategy()
            processor.set_sorting_strategy(new_sorting)
            processor.set_search_strategy(new_search)
            demonstrate_processing(processor, array)
        else:
            break
    
    print_separator()
    print("Дякуємо за використання програми!")
    print_separator()


if __name__ == "__main__":
    main()

