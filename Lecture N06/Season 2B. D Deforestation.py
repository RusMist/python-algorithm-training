# 00:00
# 01:21

def Deforestation():
    
        def left_bin_search(seq, l, r, check, params):

            while l < r:
                m = (l + r) // 2
                if check(seq, m, params):
                    r = m
                else:
                    l = m + 1
            return l


        def check(seq, m, params):
            A, K, B, M, X = params

            X -= A * m - A * (m // K)
            X -= B * m - B * (m // M)
            return X <= 0


        params = list(map(int, input().split()))
        A, K, B, M, X = params
        l, r = 1, 2 * X // min(A, B)
        seq = []
        
        return left_bin_search(seq, l, r, check, params)



print(Deforestation())
                
