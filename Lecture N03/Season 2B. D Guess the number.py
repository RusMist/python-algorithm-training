def guess_the_number(n):

    set_possible_numbers = set(range(1, n + 1))
    set_test_numbers = input()

    while set_test_numbers != "HELP":
        set_test_numbers = set(map(int, set_test_numbers.split()))
        answer = input()
        
        if answer == "YES":
            set_possible_numbers &= set_test_numbers
        else:
            set_possible_numbers -= set_test_numbers

        set_test_numbers = input()

    return [i for i in range(1, n + 1) if i in set_possible_numbers]

n = int(input())
print(*guess_the_number(n))
