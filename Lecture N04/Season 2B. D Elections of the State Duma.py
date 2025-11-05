def Elections_of_Duma():

    from sys import stdin

    def name_votes(line):
        a = line.split()
        return " ".join(a[:len(a) - 1]), int(a[-1])
        

    elections = []
    line = stdin.readline().strip()
    while line:
        name, votes = name_votes(line)
        elections.append((name, int(votes)))
        # Вроде бы словарь тоже сохраняет ключи в том порядке,
        # в котором они записывались, но пусть будет список
        line = stdin.readline().strip()
    smvotes = 0
    for i in elections:
        smvotes += i[1]
    divider = smvotes / 450
    sits = 0
    for i in range(len(elections)):
        # a.b = votes / divider
        a = elections[i][1] * 450 // smvotes # ПЕРЕХОДИМ К ЦЕЛЫМ ЧИСЛАМ
        sits += a
        b = elections[i][1] * 450 % smvotes # ПЕРЕХОДИМ К ЦЕЛЫМ ЧИСЛАМ
        elections[i] = (-b, -elections[i][1], i, elections[i][0], a)
        #              (дробная, голоса, индекс, название, целая)

    sorted_elections = sorted(elections)
    i = 0
    while sits < 450 and i < len(sorted_elections):
        elections[sorted_elections[i][2]] = (sorted_elections[i][0],
                                             sorted_elections[i][1],
                                             sorted_elections[i][2],
                                             sorted_elections[i][3],
                                             sorted_elections[i][4] + 1)
        sits += 1
        i += 1

    for i in elections:
        print(i[-2], i[-1])
    

Elections_of_Duma()
