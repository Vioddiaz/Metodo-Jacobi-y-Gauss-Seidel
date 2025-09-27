def gauss_seidel(A, b, x0=None, tol=1e-6, max_iter=10000):
    n = len(b)
    x = [0.0]*n if x0 is None else x0[:]
    for _ in range(max_iter):
        x_old = x[:]
        for i in range(n):
            s1 = sum(A[i][j]*x[j] for j in range(i))
            s2 = sum(A[i][j]*x_old[j] for j in range(i+1, n))
            x[i] = (b[i] - s1 - s2) / A[i][i]
        if max(abs(x[i]-x_old[i]) for i in range(n)) < tol:
            return x
    return x

def resolver_canteras_gauss_seidel():
    A = [
        [0.55, 0.25, 0.25],
        [0.30, 0.45, 0.20],
        [0.15, 0.30, 0.55]
    ]
    b = [4800.0, 5800.0, 5700.0]
    x = gauss_seidel(A, b, x0=[0,0,0], tol=1e-6)
    print("Volúmenes a extraer (m^3) con Gauss-Seidel:")
    print(f"Cantera 1 (x1): {x[0]:.4f}")
    print(f"Cantera 2 (x2): {x[1]:.4f}")
    print(f"Cantera 3 (x3): {x[2]:.4f}")

if __name__ == "__main__":
    resolver_canteras_gauss_seidel()

