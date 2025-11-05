# M >= N
# N, M - (групп, аудиторий)
# X1, X2, ... - человек
# Y1, Y2, ... - компьютеров

# 01:10
# 02:12

##5 7
##1 2 4 4 6
##1 2 3 3 4 8 9
##4
##2 3 6 7 0
    

def Euch_with_a_computer(n, m, X, Y):
    X = [(0, 0)] + [(val + 1, i + 1) for i, val in enumerate(X)]
    Y = [(0, 0)] + [(val, i + 1) for i, val in enumerate(Y)]
    X, Y = sorted(X, key = lambda x: x[0]), sorted(Y, key = lambda x: x[0])
    answ = ['0'] * (n + 1)
    i_y = 1
    count = 0
    for i_x in range(1, len(X)):
        while i_y < len(Y) and Y[i_y][0] < X[i_x][0]:
            i_y += 1
        if i_y >= len(Y):
            continue
        answ[X[i_x][1]] = str(Y[i_y][1])
        count += 1
        i_y += 1

    return count, ' '.join(answ[1:])
    


n, m = map(int, input().split())
X = list(map(int, input().split()))
Y = list(map(int, input().split()))
print(*Euch_with_a_computer(n, m, X, Y), sep='\n')

