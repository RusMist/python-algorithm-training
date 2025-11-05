def largest_product(seq):

    if len(seq) == 2:
        return min(seq), max(seq)
    
    # max among positive numbers
    xp1, xp2 = -1, -1

    # min among negative numbers
    xn1, xn2 = 1, 1

    for i in seq:
        if i > xp1:
            xp2 = xp1
            xp1 = i
        elif i > xp2:
            xp2 = i
        elif i < xn1:
            xn2 = xn1
            xn1 = i
        elif i < xn2:
            xn2 = i

    # if there are three or more elements in seq:
    if xp1 > -1 and xp2 > -1:
        product_1 = xp1 * xp2
    else:
        product_1 = -1

    if xn1 < 1 and xn2 < 1:
        product_2 = xn1 * xn2
    else:
        product_2 = -1

    

    return (xp2, xp1) if product_1 > product_2 else (xn1, xn2)



seq = [int(i) for i in input().split()]
print(*largest_product(seq))
        

    
