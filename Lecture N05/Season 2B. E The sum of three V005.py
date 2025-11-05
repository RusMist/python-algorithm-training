# 02:46
# 04:40

# 2 часа...

# V002
##Запихнул создание всех возможных сочетаний внутрь основной функции,
##чтобы ускорить - не помогло


##В разборе ДЗ предлагается просто перебирать A и B,
##используя словарь для нахождения соответствующего C.
##В теории это O(N^2), но константа может быть высокой
##
##Второй вариант - фактически то, то у меня уже написано
##Тогда непонятно почему моё решение не заходит


# V003
# Модифицировал перебор всех возможных индексов для одинаковых значений

# V004
# Теперь минимальная комбинация запоминается по ходу программ

# V005
# Модифицировал начальный ввод, а также общий цикл:
# теперь он через while и пропускает все одинаковые ai

# 14
# 1 1 2 3 5
# 2 3 3 4 5 5 5 5 5
# 1 1 1 1 1 5 6 7

def sum_of_three(s):

    row_a, row_b, row_c = input().split(), input().split(), input().split()
    an, bn, cn = int(row_a[0]), int(row_b[0]), int(row_c[0])
    
    aseq = [(int(row_a[i]), i - 1) for i in range(1, an + 1)]
    bseq = [(int(row_b[i]), i - 1) for i in range(1, bn + 1)]
    cseq = [(int(row_c[i]), i - 1) for i in range(1, cn + 1)]
    
    answ = (an, bn, cn)
    aseq, bseq, cseq = sorted(aseq), sorted(bseq), sorted(cseq)
    
    rj, rk = len(bseq) - 1, len(cseq) - 1
    i = 0
    while i < an:
        ai = aseq[i][0]
        new_s = s - ai
        while bseq[rj][0] >= new_s and rj >= 0:
            rj -= 1 # правая граница B
        while cseq[rk][0] >= new_s and rk >= 0:
            rk -= 1 # правая граница C
        j = 0
        k = rk
        while j <= rj and k >= 0:
            bj, ck = bseq[j][0], cseq[k][0]
            if bj + ck > new_s:
                k -= 1
            elif bj + ck < new_s:
                j += 1
            else:
                x1 = aseq[i][1] # Минимальный т.к. до этого было sorted
                x2 = bseq[j][1] # Минимальный т.к. до этого было sorted
                j += 1
                while j <= rj and bseq[j][0] == bj:
                    j += 1
                k -= 1
                while k >= 0 and cseq[k][0] == ck:
                    k -= 1
                x3 = cseq[k + 1][1] # Минимальный т.к. до этого было sorted
                if (x1, x2, x3) < answ:
                    answ = (x1, x2, x3)
        while i < an - 1 and aseq[i + 1][0] == ai:
            i += 1 # Пропускаем все одинаковые ai с большими индексами
        i += 1
    if answ == (an, bn, cn):
        return -1
    else:
        return ' '.join([str(i) for i in answ])
                
                

s = int(input())
print(sum_of_three(s))


