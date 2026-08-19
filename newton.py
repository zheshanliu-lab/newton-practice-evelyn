def first_derivative(f, x, h=1e-5):
    """return the first derivative of a function"""
    return (f(x + h) - f(x)) / h


def newton(f, x0, tol, max_iter):

    """return an optimized value with a starting x0 and newton formula"""

    df = lambda x: first_derivative(f, x)
    d2f = lambda x: first_derivative(df, x)

    x = x0

    for i in range(max_iter):
        new_x = x - df(x) / d2f(x)
        if abs(new_x - x) < tol:
            return new_x
        x = new_x

    return new_x
