def car_numbers():

    # список показаний свидетелей
    M = int(input())
    list_witness = [set(range(20))] * M
    for i in range(M):
        list_witness[i] = set(input())

    # список номеров с количеством совпадений с показанимями свидетелей
    N = int(input())
    list_coincidence = [['', 0] for _ in range(N)]
    max_coincidence = 0
    for i in range(N):
        list_coincidence[i][0] = input()
        for j in range(M):
            if list_witness[j] <= set(list_coincidence[i][0]):
                list_coincidence[i][1] += 1
        if max_coincidence < list_coincidence[i][1]:
            max_coincidence = list_coincidence[i][1]

    # номера с максимальным количеством совпадений
    for i in range(N):
        if list_coincidence[i][1] == max_coincidence:
            print(list_coincidence[i][0])
        

car_numbers()
