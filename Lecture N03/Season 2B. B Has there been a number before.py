def was_the_number_before(seq):
    set_numbers = set()
    for num in seq:
        if num in set_numbers:
            print("YES")
        else:
            print("NO")

        set_numbers.add(num)


seq = list(map(int, input().split()))
was_the_number_before(seq)
