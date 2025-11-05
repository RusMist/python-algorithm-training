# 01:11
# 01:40

def task_B():

    def left_bin_search(seq, l, r, x):

        m = (l + r) // 2
        while l < r:
            if seq[m] >= x:
                r = m
            else:
                l = m + 1
            m = (l + r) // 2
        if seq[l] == x:
            return l
        else:
            return -1


    def right_bi_search(seq, l, r, x):

        m = (l + r + 1) // 2
        while l < r:
            if seq[m] <= x:
                l = m
            else:
                r = m - 1
            m = (l + r + 1) // 2
        if seq[r] == x:
            return r
        else:
            return -1


    N = int(input())
    seq = list(map(int, input().split()))
    M = int(input())
    find = list(map(int, input().split()))
    l, r = 0, len(seq) - 1
    set_find = set(find)
    answ = ['0 0'] * M
    for i in range(len(find)):
        x = find[i]
        if x in set_find:
            answ[i] = str(left_bin_search(seq, l, r, x) + 1) + ' ' + \
                      str(right_bi_search(seq, l, r, x) + 1)
    return '\n'.join(answ)
            


print(task_B())      

        
                
