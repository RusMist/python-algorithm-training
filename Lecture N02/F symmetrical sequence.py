def symmetrical_part(N, seq):

    def is_symmetrical(seq, last_ind):
        right_seq_1 = seq[last_ind::1]
        right_seq_2 = seq[last_ind + 1::1]

        ln_right_1 = len(right_seq_1)
        ln_right_2 = len(right_seq_2)

        left_seq = seq[last_ind::-1]

        ln_left = len(left_seq)

        if left_seq[:ln_right_1] == right_seq_1:
            return ln_left - ln_right_1
        elif left_seq[:ln_right_2] == right_seq_2:
            return ln_left - ln_right_2
        else:
            return -1


    if N % 2 == 0:
        last_ind = N // 2 - 1
    else:
        last_ind = N // 2
        
    M = is_symmetrical(seq, last_ind)
    
    while last_ind < N - 1 and M < 0:
        last_ind += 1
        M = is_symmetrical(seq, last_ind)

    print(M)
    print(*seq[:M][::-1])
    

N = int(input())
seq = [int(i) for i in input().split()]

symmetrical_part(N, seq)

