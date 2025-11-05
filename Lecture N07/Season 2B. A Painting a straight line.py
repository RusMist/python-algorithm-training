# 00:00
# 00:31

##10 20
##11 30
##11 15
##34 35

# Начало записи: 0 -> 1
# Конец записи: 1 -> 0

def length_painted_line():

    N = int(input())
    all_points = []
    for i in range(N):
        start_point, end_point = map(int, input().split())
        start_point, end_point = (start_point, 1), (end_point, -1)
        # point: (cord, 1 - begin / -1 - end)
        all_points.extend([start_point, end_point])

    all_points.sort(key=lambda x: (x[0], -x[1]))
    # Сначала по координате, потом начало нового отрезка и
    # уже после закрытие старого

    count = 0 # count lines on point
    sum_length = 0
    for i in range(len(all_points)):
        if count == 0 and all_points[i][1] == 1:
            x = all_points[i][0]
        elif count == 1 and all_points[i][1] == -1:
            sum_length += all_points[i][0] - x
            # если будет отрезок без начала, то возникнет ошибка
        count += all_points[i][1]
    return sum_length
        
    
print(length_painted_line())
    
        
