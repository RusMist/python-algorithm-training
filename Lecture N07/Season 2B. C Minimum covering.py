# 00:40
# 01:32

##Sample In:
## 10
## -9 -3
## -4 -3
## -1 0
## 0 5
## 1 4
## 3 6
## 6 9
## 9 20
## 6 7
## 7 8
## 3 3
## 0 5
##Sample Out:
## 0 5
## 3 6
## 6 9
## 9 20


def minimum_segments():

    from sys import stdin

    M = int(input())
    all_points = []
    st = stdin.readline().strip()
    while st != "0 0" and st != '':
        all_points.append(tuple(map(int, st.split())))
        st = stdin.readline().strip()
    all_points.sort()

##    print(all_points)
    x = 0 # До куда уже дошли
    i = 0 # Сколько отрезков уже просмотрели
    max_x = 0
    i_max = 0
    answ = []
##    print(i)
    find = True
    while x < M and i < len(all_points) and find:
        find = False
        while i < len(all_points) and all_points[i][0] <= x:
            if all_points[i][1] > max_x:
                max_x = all_points[i][1]
                i_max = i
                find = True
            i += 1
        x = max_x
        answ.append(i_max)

    if x >= M:
        return '\n'.join([str(len(answ))] +
                         [f"{all_points[i][0]} {all_points[i][1]}"
                          for i in answ])
    else:
        return "No solution"



print(minimum_segments())
