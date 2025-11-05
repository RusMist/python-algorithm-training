##Z - квартир на этаже
## K = (P - 1) * M * Z + (N - 1) * Z + X = Z * (M * (P - 1) + N - 1) + X
## 0 <= X < Z
## 1 <= P <= K
## 1 <= N <= M

##Ещем P и N по известным M, K и возможно Z:
##    Знаем Z:
##        Z = 1:
##            X = 0
##            M = 1:
##                N = 1
##                P - находим: P = K + 1
##            M >= 2:
##                Сначала находим P (делим нацело на M)
##                Потом находим N (по остатку)
##        Z >= 2:
##            0 <= X <= 1
##            M = 1:
##                N = 1
##                P - находим
##            M >= 2:
##                Сначала находим P (делим нацело на M)
##                Потом находим N (по остатку)
##    Не знаем Z:
##        M = 1:
##            N = 1
##            K = 1:
##                P = 1
##            K >= 2:
##                K = Z * (P - 1) + X
##                P - НЕ ЗНАЕМ
##        M >= 2:
##            K = 1:
##                P = 1
##                N = 1
##            K >= 2:
##                P = 1 если K <= M
##                N - НЕ ЗНАЕМ
                

##Знаем:
##    M, P, N, K
##    B = (M * (P - 1) + N - 1)
##Ищем: Z
##Уравнение: K = Z * (M * (P - 1) + N - 1) + X
##
##B = 0:
##    K = Z * 0 + X
##    M = 1
##    N = 1
##    P = 1
##    Z - не найти
##B = 1:
##    K = Z + X (0 <= X < Z)
##    K = 1:
##        Z = 1
##    K = 2:
##        Z = 2
##    K >= 3:
##        Z - не найти
##B >= 2:
##    K = B * Z + X (0 <= X < Z)
##    Одназначно находим Z через перебор Z: 1, 2, 3, 4, ...
##    
            


def P_N(K1, M, K2, P2, N2):

    def flats(M, Z, P, N):
        return ((P - 1) * M * Z + (N - 1) * Z + 1, \
                (P - 1) * M * Z + (N - 1) * Z + Z - 1)

    
    # Начальная проверка
    if K1 <= 0 or M <= 0 or K2 <= 0 or P2 <= 0 or N2 <= 0:
        return -1, -1
    
    if not ((1 <= P2 <= K2) and (1 <= N2 <= M)):
        return -1, -1


    # Находим Z (количество квартир на этаже)
    B = M * (P2 - 1) + N2 - 1
    
    Z_bool = False # Нашли Z или нет
    Z = -1

    
    if B == 0:
        Z_bool = False
    elif B == 1:
        if K == 1:
            Z_bool = True
            Z = 1
            #Нашли Z
        elif K == 2:
            Z_bool = True
            Z = 2
            #Нашли Z
        else:
            Z_bool = False
    elif B >= 2:
        Z = 1
        x1, x2 = flats(M, z, P2, N2)
        if K2 < x1:
            return -1, -1
        else:
            while K2 > x2:
                Z += 1
                x1, x2 = flats(M, z, P2, N2)
            #Нашли Z
    else:
        # Отрицательное B
        Z_bool = False
        return -1, -1


    # Looking for P and N by the known M, K and possibly Z:
    if Z_bool == False:
        if M == 1:
            N1 = 1
            if K1 == 1:
                P1 = 1
            elif K1 >= 2:
                P1 = 0
            else:
                return -1, -1
        if M >= 2:
            if K1 == 1:
                N1 = 1
                P1 = 1
            elif K1 >= 2:
                N1 = 0
                if K1 <= M:
                    P1 = 1
                else:
                    P1 = 0
    else: # Z_boll == True
        
            
                
    
            
            




K1, M, K2, P2, N2 = map(int, input().split())





