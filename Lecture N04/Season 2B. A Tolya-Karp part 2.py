def Tolya_Karp_part_2():

    dict_color_number = {}
    n = int(input())
    for i in range(n):
        d_i, a_i = map(int, input().split())
        dict_color_number[d_i] = dict_color_number.get(d_i, 0) + a_i

    print("\n".join(str(d_i) + ' ' + str(dict_color_number[d_i])  for d_i \
                     in sorted(dict_color_number.keys())))

    
Tolya_Karp_part_2()
