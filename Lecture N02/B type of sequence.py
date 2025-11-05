def is_list_growing():

    def type_ckecking(x2, x1, result):
        # x1 - first
        # x2 - second

        # result[0]: is_constant
        # result[1]: is_scending
        # result[2]: is_weakly_ascending
        # result[3]: is_descending
        # result[4]: is_weakly_descending
        # result[5]: is_random
        
        if x1 == x2:
            result[1] = False
            result[3] = False
        elif x1 > x2:
            result[0] = False
            result[3] = False
            result[4] = False
        else:
            result[0] = False
            result[1] = False
            result[2] = False
    
            
    x2 = int(input())
    if x2 == -2e9:
        return "empty"

    x1 = int(input())
    if x1 == -2e9:
        return "only one element"

    result = [1, 1, 1, 1, 1, 1]
        
    while x1 != -2e9:
        type_ckecking(x2, x1, result)
        
        x2 = x1
        x1 = int(input())

    if result[0] == True:
        return "CONSTANT"
    elif result[1] == True:
        return "ASCENDING"
    elif result[2] == True:
        return "WEAKLY ASCENDING"
    elif result[3] == True:
        return "DESCENDING"
    elif result[4] == True:
        return "WEAKLY DESCENDING"
    else:
        return "RANDOM"

        
print(is_list_growing()) 

