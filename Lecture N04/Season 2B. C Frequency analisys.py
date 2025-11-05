def US_Elections():

    from sys import stdin

    dict_words = {}
    line = stdin.readline().strip()
    while line:
        for word in line.split():
            dict_words[word] = dict_words.get(word, 0) + 1
        line = stdin.readline().strip()

    
    sorted_dict = sorted(dict_words.items(), key=lambda x: (-x[1], x[0]))
    return "\n".join(word for word, _ in sorted_dict)
 
            
    
print(US_Elections())
