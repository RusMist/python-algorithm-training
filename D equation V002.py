def squeare_root_equation(a, b, c):
    if c < 0:
        return "NO SOLUTION"
    elif a == 0 and b != c ** 2:
        return "NO SOLUTION"
    elif a == 0 and b == c ** 2:
        return "MANY SOLUTIONS"
    else:
        solution = (c ** 2 - b) / a
        if solution == int(solution):
            return int(solution)
        else:
            return "NO SOLUTION"


a = int(input())
b = int(input())
c = int(input())


print(squeare_root_equation(a, b, c))
