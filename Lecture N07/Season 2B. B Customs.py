# 00:33
# 00:45

##Sample In:
##3
##3 2
##4 2
##5 2
##Sample Out:
##2
##=> сначала заканчивается старый осмотр, а уже после начинается новый


def min_number_devices():

    N = int(input())
    all_points = []
    for i in range(N):
        start_p, end_p = map(int, input().split())
        start_p, end_p = (start_p, 1), (start_p + end_p, -1)
        # Сначала уход: -1, а потом приход: +1
        all_points.extend([start_p, end_p])
    all_points.sort() # Сначала уход: -1, а потом приход: +1

    count = 0
    max_count = 0
    for i in range(len(all_points)):
        count += all_points[i][1]
        if count > max_count:
            max_count = count
        elif count < 0:
            print("Есть неоткрытые")
            return -1

    return max_count
    
print(min_number_devices())
    
        
