def weddle_rule(a, b, n):
    """
    Weddle's Rule for Numerical Integration
    f : function f(x)
    a : lower limit
    b : upper limit
    n : must be multiple of 6
    """
    if n % 6 != 0:
        return "n must be multiple of 6 for Weddle's Rule"
    
    h = (b - a) / n
    x = a
    result = 0
    
    for i in range(0, n, 6):
        result += (3*h/10) * (
            f(x) 
            + 5*f(x + h) 
            + f(x + 2*h) 
            + 6*f(x + 3*h) 
            + f(x + 4*h) 
            + 5*f(x + 5*h) 
            + f(x + 6*h)
        )
        x += 6*h
    
    return result


# Example: ∫0^6 (x^2) dx = [x^3 / 3] from 0 to 6 = 72
def f(x):
    return x * x

print(weddle_rule(a = 0, b = 6, n = 6))  # Expected ≈ 72
