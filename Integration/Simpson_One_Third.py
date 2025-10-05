def simpson_one_third(a, b, n):
    """
    Simpson's 1/3 Rule for Numerical Integration
    f : function f(x)
    a : lower limit
    b : upper limit
    n : must be even
    """
    if n % 2 != 0:
        return "n must be even for Simpson's 1/3 Rule"
    
    h = (b - a) / n
    result = f(a) + f(b)
    
    for i in range(1, n):
        if i % 2 == 0:  # even index
            result += 2 * f(a + i * h)
        else:  # odd index
            result += 4 * f(a + i * h)
    
    return (h / 3) * result

# Example: ∫0^1 (x^2) dx
def f(x):
    return x * x

print(simpson_one_third(a=0, b=1, n=10))  # Expected ≈ 0.3333
