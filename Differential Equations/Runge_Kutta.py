def runge_kutta_4(x0, y0, h, n):
    """
    Runge-Kutta 4th Order Method (RK4)
    """
    x, y = x0, y0
    result = [(x, y)]
    for i in range(n):
        k1 = f(x, y)
        k2 = f(x + h/2, y + (h/2)*k1)
        k3 = f(x + h/2, y + (h/2)*k2)
        k4 = f(x + h, y + h*k3)
        y = y + (h/6)*(k1 + 2*k2 + 2*k3 + k4)
        x = x + h
        result.append((x, y))
    return result

# Example: dy/dx = x + y
def f(x, y):
    return x + y

#y(0) = 1
solution = runge_kutta_4(x0=0, y0=1, h=0.1, n=10)
print(solution)
