# 03:27
# 

def quick_search():

    def left_bin_search(l, r, seq, x):

        m = (l + r) // 2
        while l < r:
            if seq[m] >= x:
                r = m
            else:
                l = m + 1
            m = (l + r) // 2
        return l


    def right_bin_search(l, r, seq, x):

        m = (l + r + 1) // 2
        while l < r:
            if seq[m] <= x:
                l = m
            else:
                r = m - 1
            m = (l + r + 1) // 2
        return r


    N = int(input())
    seq = list(map(int, input().split()))
    seq.sort()
    K = int(input())
    answ = [0] * K
    l, r = 0, len(seq) - 1
    lmin, rmax = seq[l], seq[r]
    for i in range(K):
        x1, x2 = map(int, input().split())
        if x1 > x2:
            x1, x2 = x2, x1
        if not (x1 < lmin and x2 < lmin or x1 > rmax and x2 > rmax):
            a = right_bin_search(l, r, seq, x2) - left_bin_search(l, r, seq, x1) + 1
            answ[i] = a

    return ' '.join(map(str, answ))


print(quick_search())      

        
                
