# 02:46
# 04:40

# 2 часа...

##Запихнул создание всех возможных сочетаний внутрь основной функции,
##чтобы ускорить - не помогло



##В разборе ДЗ предлагается просто перебирать A и B,
##используя словарь для нахождения соответствующего C.
##В теории это O(N^2), но константа может быть высокой
##
##Второй вариант - фактически то, то у меня уже написано
##Тогда непонятно почему моё решение не заходит

# 14
# 1 1 2 3 5
# 2 3 3 4 5 5 5 5 5
# 1 1 1 1 1 5 6 7

def sum_of_three(s):

    an, *aseq = list((int(x), i - 1) for i, x in enumerate(input().split()))
    bn, *bseq = list((int(x), i - 1) for i, x in enumerate(input().split()))
    cn, *cseq = list((int(x), i - 1) for i, x in enumerate(input().split()))
    an, bn, cn = an[0], bn[0], cn[0]
    answ = []

    aseq, bseq, cseq = sorted(aseq), sorted(bseq), sorted(cseq)
    
    rj, rk = len(bseq) - 1, len(cseq) - 1
    for ai, i in aseq:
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
                # Найдём все равные значения bseq[j][0] и cseq[k][0],
                # чтобы записать все возможные их сочетания
                bj_var, ck_var = [bseq[j][1]], [cseq[k][1]]
                k -= 1
                j += 1
                while k >= 0 and cseq[k][0] == ck:
                    ck_var.append(cseq[k][1])
                    k -= 1
                while j <= rj and bseq[j][0] == bj:
                    bj_var.append(bseq[j][1])
                    j += 1
                for x1 in range(len(bj_var)):
                    for x2 in range(x1, len(ck_var)):
                        answ.append((i, bj_var[x1], ck_var[x2]))
    if answ == []:
        return -1
    else:
        return ' '.join([str(i) for i in min(answ)])
                
                

s = int(input())
print(sum_of_three(s))


