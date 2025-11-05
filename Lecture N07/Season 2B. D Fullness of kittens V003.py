### 01:33
### 03:04

##Sample In:
##5 6
##2 5 3 5 7
##-1 4
##2 5
##1 2
##2 3
##-1 100
##7 100
##Sample Out:
##2 4 1 2 5 1

##V002
##Заменил словарь на список. По факту надобности именно в словаре не было.

##V003
##Использовал префиксные суммы для подсчёта количества котят на отрезках

def number_of_kittens():

    n, m = map(int, input().split())
    all_events = [0] * (n + 2 * m)
    # event: (x, type, index)
    # types: 1 - open, 2 - cat, 3 - close
    # Чтобы коты попадали как в только что открытые отрезки,
    # так и в только что закрытые (после sort)
    # index - индекс отрезка
    all_events[:n] = ((int(i), 2) for i in input().split())
    j = 0
    for i in range(n, n + 2 * m, 2):
        start_point, end_point = map(int, input().split())
        all_events[i] = (start_point, 1, j)
        all_events[i + 1] = (end_point, 3, j)
        j += 1

    all_events.sort()
##    print(all_events)
    prefix_kittens = [0] * (1 + len(all_events))
    asnw = [0] * m
    for i in range(len(all_events)):
        prefix_kittens[i + 1] = prefix_kittens[i]
        if all_events[i][1] == 1:
            asnw[all_events[i][2]] = i + 1
        elif all_events[i][1] == 2:
            prefix_kittens[i + 1] += 1
        elif all_events[i][1] == 3:
            asnw[all_events[i][2]] = prefix_kittens[i + 1] - prefix_kittens[asnw[all_events[i][2]]]

    return ' '.join([str(i) for i in asnw])

    
##print(help(set().discard))
##print(help(set().remove))
print(number_of_kittens())
##n = 5
##m = 10
##for i in range(n, n + 2 * m, 2):
##    print(i)
