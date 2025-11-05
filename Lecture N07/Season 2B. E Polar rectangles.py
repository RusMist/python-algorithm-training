### 03:04
### 04:05


def polar_rectangle_area():

    from math import pi

    N = int(input())

    r_points = [0] * 2 * N
    phi_points = []
    for i in range(N):
        r1, r2, phi1, phi2 = map(float, input().split())
        r_points[2 * i] = (r1, 1)
        r_points[2 * i + 1] = (r2, -1)
        if phi1 < phi2:
            phi_points.extend([(phi1, 1), (phi2, -1)])
        else:
            phi_points.extend([(0, 1), (phi2, -1), (phi1, 1), (2 * pi, -1)])
                              
    r_points.sort()
    phi_points.sort()
##    print(r_points)
##    print(phi_points)

    now_sum = 0
    required_sum = len(r_points) // 2 # При условии что скобка имеет вес +-1
##    print(required_sum)
    for i in range(len(r_points) // 2):
        now_sum += r_points[i][1]
##        print(now_sum)
    if now_sum != required_sum:
        return 0
    r1 = r_points[len(r_points) // 2 - 1][0]
    r2 = r_points[len(r_points) // 2][0]
    r_area = (r1, r2)
##    print(r_area)

    phi_area = []
    now_sum = 0
    required_sum = len(r_points) // 2 # По факту количество точек
    for i in range(len(phi_points)):
        now_sum += phi_points[i][1]
        if now_sum == required_sum - 1 and phi_points[i][1] == -1:
            phi_area.append((phi_points[i - 1][0], phi_points[i][0]))
    if phi_area == []:
        return 0
##    print(phi_area)

    r_area = r_area[1]**2 - r_area[0]**2
    phi_area = sum([i[1] - i[0] for i in phi_area]) / 2
    return r_area * phi_area
            
    

print(polar_rectangle_area())
