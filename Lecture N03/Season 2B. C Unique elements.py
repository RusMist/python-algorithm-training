def unique_elements(seq):
    set_all_numbers = set()
    set_unique_numbers = set()

    # Находим уникальные элементы
    for num in seq:
        if num not in set_all_numbers:
            set_unique_numbers.add(num)
            set_all_numbers.add(num)
        else:
            set_unique_numbers.discard(num)

    # Вывод уникальных элементов
    for num in seq:
        if num in set_unique_numbers:
            print(num, end=' ')


seq = list(map(int, input().split()))
unique_elements(seq)
