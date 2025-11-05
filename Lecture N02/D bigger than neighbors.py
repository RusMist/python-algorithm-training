def bigger_than_neighbors(seq):

    def is_bigger(x1, x2, x3):
        return x2 > x1 and x2 > x3


    ln = len(seq)
    
    if ln < 3:
        return 0
    else:
        count = 0
        for ind in range(1, ln - 1):
            if is_bigger(seq[ind - 1], seq[ind], seq[ind + 1]):
                count += 1

    return count


seq = [int(i) for i in input().split()]

print(bigger_than_neighbors(seq)) 

