# 02:33
# 02:59

def prefix_sum(m, n):
    num = [0]
    num.extend((int(i) for i in input().split())) # 0, 1, ..., m - номер/индекс
    pref_num = [0] * (m + 2) # 0, 1, ..., m, m + 1 - номер/индекс

    for i in range(1, m + 2):
        pref_num[i] = pref_num[i - 1] + num[i - 1]

    answ = []
    for i in range(n):
        x1, x2 = map(int, input().split())
        answ.append(str(pref_num[x2 + 1] - pref_num[x1]))

    return '\n'.join(answ)


print(prefix_sum(*(int(i) for i in input().split())))



# list1.extend(list2) изменият list1 и возвращает none
# join работает со строками, не с числами

    
