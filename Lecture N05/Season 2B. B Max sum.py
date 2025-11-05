# 03:52
# -5 0 -2 1 -8 -2 3 6 9 -1 4 5 1 9 -100 20
# 

n = int(input())
a = list(map(int, input().split()))
s = 0
mx = a[0]
for i in a:
    s += i
    mx = max(mx, s)
    if s < 0:
        s = 0
print(mx)



    
