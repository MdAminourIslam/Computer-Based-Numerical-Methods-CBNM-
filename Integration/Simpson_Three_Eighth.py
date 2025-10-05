def simpson_three_eighth(a, b, n):
    """
    Simpson's 3/8 Rule for Numerical Integration
    f : function f(x)
    a : lower limit
    b : upper limit
    n : must be multiple of 3
    """
    if n % 3 != 0:
        return "n must be multiple of 3 for Simpson's 3/8 Rule"
    
    h = (b - a) / n
    result = f(a) + f(b)
    
    for i in range(1, n):
        if i % 3 == 0:
            result += 2 * f(a + i * h)
        else:
            result += 3 * f(a + i * h)
    
    return (3 * h / 8) * result

# Example: ∫0^1 (x^2) dx
def f(x): 
    return x * x

print(simpson_three_eighth(a = 0, b = 1, n = 9))  # Expected ≈ 0.3333
