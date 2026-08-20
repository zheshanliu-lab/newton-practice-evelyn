import numdifftools as nd
import numpy as np

def newton_multivariate(f, x0, tol=1e-5, max_iter=100):
    x = np.array(x0, dtype=float)

    grad_func = nd.Gradient(f)
    hessian_func = nd.Hessian(f)

    for i in range(max_iter):
        grad = grad_func(x)
        H = hessian_func(x)

        step = np.linalg.solve(H, grad)
        new_x = x - step

        if np.linalg.norm(new_x - x) < tol:
            return new_x

        x = new_x

    return x
