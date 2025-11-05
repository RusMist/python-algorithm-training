tel_new = input()

tel_1 = input()
tel_2 = input()
tel_3 = input()

simvols = ["-", "(", ")", "+", " "]
numbers = [tel_new, tel_1, tel_2, tel_3]

for i in range(len(numbers)):
    for simv in simvols:
        numbers[i] = numbers[i].replace(simv, '')
    if len(numbers[i]) == 11:
        numbers[i] = numbers[i][-10:]
    elif len(numbers[i]) == 7:
        numbers[i] = '495' + numbers[i]
    elif len(numbers[i]) != 10:
        print("Странный номер")

for i in range(1, len(numbers)):
    if numbers[i] == numbers[0]:
        print("YES")
    else:
        print("NO")



