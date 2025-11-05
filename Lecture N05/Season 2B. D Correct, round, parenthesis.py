# 02:24
# 02:42


# (())() - YES
# (()))() - NO

def Correct_seq(seq):

    new_seq = list(map(lambda x: 1 if x == "(" else -1, seq))
    prefix_seq = [0] * (len(new_seq) + 1)
    for i in range(1, len(prefix_seq)):
        prefix_seq[i] = prefix_seq[i - 1] + new_seq[i - 1]
        if prefix_seq[i] < 0:
            return "NO"
    if prefix_seq[-1] == 0:
        return "YES"
    else:
        return "NO"
    


print(Correct_seq(input()))

