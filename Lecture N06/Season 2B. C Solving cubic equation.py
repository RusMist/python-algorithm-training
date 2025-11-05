# 01:44
# 01:

def Solving_cubic_equation():
    # a * x**3 + b * x**2 + c * x + d = 0
    # a != 0
    # Так как известно что корень ровно один, то у нас нет случая касания =>
    # функция меняет знак

    def left_bin_search(func, l, r, eps, a):
        while r - l > eps:
            m = (l + r) / 2
            if (a > 0 and func(m) > 0) or (a < 0 and func(m) < 0):
                r = m
            else:
                l = m

        return (l + r) / 2


    a, b, c, d = map(int, input().split())

    func = lambda x: a * x**3 + b * x**2 + c * x + d
    l, r = -2000, 2000
    eps = 1e-9
    return left_bin_search(func, l, r, eps, a)
            

print(Solving_cubic_equation())    
        
                
