def is_list_growing(list_numbers):
    ln = len(list_numbers)
    if ln == 1:
        return "YES"
    elif ln >= 2:
        x1 = list_numbers[0] 
        for i in range(1, ln):
            x2 = x1
            x1 = list_numbers[i]
            if x1 <= x2:
                return "NO"
        return "YES"
    else:
        print("Неверный список")
        return "wrong list"


print(is_list_growing([int(i) for i in input().split()]))
