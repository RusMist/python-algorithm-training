def squeare_root_equation(a, b, c):
    if c < 0:
        return "NO SOLUTION"
    elif a == 0 and b != c ** 2:
        return "NO SOLUTION"
    elif a == 0 and b == c ** 2:
        return "MANY SOLUTIONS"
    else:
        return (c ** 2 - b) // a


a = int(input())
b = int(input())
c = int(input())

print(squeare_root_equation(a, b, c))
