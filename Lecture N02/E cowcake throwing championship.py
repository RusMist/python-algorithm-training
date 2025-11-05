def Vasily_s_max_score(n, seq):

    def ckecking(x1, x2):
        return (x1 % 10 == 5 and x2 < x1)


    # searching of max
    # находим максимальную дальность и
    # первый индекс с максимальной длиной броска,
    # то есть индекс первого победителя

    ind_max = 0
    max_dist = seq[ind_max]
    
    for ind in range(1, n):
        if seq[ind] > max_dist:
            max_dist = seq[ind]
            ind_max = ind

    # searching for Vasiliy's distance

    find_Vasily = False
    Vasily_distance = 0
    for ind in range(ind_max + 1, n - 1):
        if ckecking(seq[ind], seq[ind + 1]):
            find_Vasily = True
            if seq[ind] > Vasily_distance:
                Vasily_distance = seq[ind]

    # determining Vasily's position
    
    if find_Vasily:
        position = 1
        for ind in range(n):
            if seq[ind] > Vasily_distance:
                position += 1
        return position
    else:
        # Not found
        return 0


n = int(input())
seq = [int(i) for i in input().split()]

print(Vasily_s_max_score(n, seq)) 

