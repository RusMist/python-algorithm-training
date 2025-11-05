# 00:25
# 01:33

def Covering_with_K_segments():
    
    def check(points, k, m):
        # m - length
        # points == sorted(points)
        # i - index first no covered point
        x = points[0] - 1
        r_bord = points[-1]
        i = 0
        # print(points, k, m, x, i)
        while k > 0 and x < r_bord:
            x = points[i] + m
            k -= 1
            while i < len(points) and points[i] <= x:
                i += 1
            # print(points, k, m, x, i)
        # print("------------")
        return x >= r_bord
             

    def left_bin_search(poits, l, r, k):
        while l < r:
            m = (l + r) // 2
            if check(points, k, m):
                r = m
            else:
                l = m + 1
        return l


    n, k = map(int, input().split())
    points = sorted(list(map(int, input().split())))
    if n <= k:
        return 0
    l, r = 0, 1 + abs(points[-1] - points[0])
    return left_bin_search(points, l, r, k)


print(Covering_with_K_segments())
