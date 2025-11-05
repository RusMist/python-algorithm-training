def nearest_number(n, seq, x):

    def abs(x1, x2):
        return max(x1 - x2, x2 - x1)


    if n == 0:
        return "empty"

    min_abs = abs(x, seq[0])
    nearest_ind = 0

    for ind in range(1, n):
        now_abs = abs(x, seq[ind])
        if now_abs == 0:
            return x
        elif now_abs < min_abs:
            min_abs = now_abs
            nearest_ind = ind

    return seq[nearest_ind]


n = int(input())
seq = [int(i) for i in input().split()]
x = int(input())
print(nearest_number(n, seq, x)) 

