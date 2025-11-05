def count_different_numbers(seq):
	set_numbers = set(seq)
	return len(set_numbers)

seq = [int(i) for i in input().split()]
print(count_different_numbers(seq))
