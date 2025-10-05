def euler(x0, y0, h, n):
    """
    Euler's Method for solving ODE
    x0 : initial x
    y0 : initial y
    h  : step size
    n  : number of steps
    """
    x, y = x0, y0
    result = [(x, y)]
    for i in range(n):
        y = y + h * f(x, y)
        x = x + h
        result.append((x, y))
    return result

# Example function: dy/dx = x + y
def f(x, y):
    return x + y

# Example: y(0) = 1
solution = euler(x0=0, y0=1, h=0.1, n=10)
print(solution)
