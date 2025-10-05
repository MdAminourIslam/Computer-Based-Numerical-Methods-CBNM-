def trapezoidal(a, b, n):
    """
    Trapezoidal Rule for Numerical Integration
    f : function f(x)
    a : lower limit
    b : upper limit
    n : number of subintervals
    """
    h = (b - a) / n
    result = f(a) + f(b)
    for i in range(1, n):
        result += 2 * f(a + i * h)
    return (h / 2) * result

# Example: ∫0^1 (x^2) dx
def f(x):
    return x ** 2

print(trapezoidal(a=0, b=1, n=10))  # Expected ≈ 0.3333
