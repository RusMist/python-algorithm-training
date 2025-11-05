def Forum(n):

    topics = {} # topic: number_of_messages
    messages = [''] * (n + 1) # [topic_of_message, ...]

    for i in range(1, n + 1):
        ind = int(input())
        if ind == 0:
            topic = input()
            input()
        else:
            topic = messages[ind]
            input()
        messages[i] = topic
        topics[topic] = topics.get(topic, 0) + 1

    max_mes = 0
    max_key = ''
    for key, val in topics.items():
        if val > max_mes:
            max_mes = val
            max_key = key
    return max_key
            

    
n = int(input())
print(Forum(n))
