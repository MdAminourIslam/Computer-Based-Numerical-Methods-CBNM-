def modified_euler(x0, y0, h, n):
    """
    Modified Euler (Heun's Method)
    General form
    """
    x, y = x0, y0
    result = [(x, y)]
    for i in range(n):
        k1 = f(x, y)
        k2 = f(x + h, y + h * k1)
        y = y + (h/2) * (k1 + k2)
        x = x + h
        result.append((x, y))
    return result


# Example: dy/dx = x + y
def f(x, y):
    return x + y   

#y(0) = 1

solution = modified_euler(x0=0, y0=1, h=0.1, n=10)
print(solution)
