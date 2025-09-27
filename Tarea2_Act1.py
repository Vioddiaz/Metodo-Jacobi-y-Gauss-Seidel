def es_diagonalmente_dominante(A):
    """
    Verifica si la matriz A es diagonalmente dominante.
    """
    n = len(A)
    for i in range(n):
        suma = sum(abs(A[i][j]) for j in range(n) if j != i)
        if abs(A[i][i]) < suma:
            return False
    return True


def jacobi(A, b, tol=1e-4, max_iter=1000):
    """
    Implementa el método de Jacobi.
    A: matriz de coeficientes (n x n)
    b: vector de términos independientes
    tol: tolerancia para la convergencia
    max_iter: número máximo de iteraciones
    Retorna: vector x con la aproximación de la solución
    """
    n = len(A)
    x = [0.0 for _ in range(n)]  # Vector inicial en ceros
    for _ in range(max_iter):
        x_new = x.copy()
        for i in range(n):
            suma = sum(A[i][j] * x[j] for j in range(n) if j != i)
            x_new[i] = (b[i] - suma) / A[i][i]
        # Verificar criterio de convergencia
        if max(abs(x_new[i] - x[i]) for i in range(n)) < tol:
            return x_new
        x = x_new
    return x  # Devuelve la mejor aproximación encontrada

def main():
    # Entrada de datos
    n = int(input().strip())  # Tamaño del sistema
    A = []
    b = []
    for _ in range(n):
        fila = list(map(float, input().split()))
        A.append(fila[:-1])  # Coeficientes de la matriz
        b.append(fila[-1])   # Término independiente

    # Verificar diagonal dominante
    if not es_diagonalmente_dominante(A):
        print("DND")
        print("0")
        return

    # Resolver con Jacobi
    x = jacobi(A, b)

    print("DD")
    print(" ".join(f"{valor:.4f}" for valor in x))


if __name__ == "__main__":
    main()
