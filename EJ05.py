def leer():
    while True:
        try:
            n = int(input("Ingrese N (>=3): "))
            if n >= 3:
                return n
        except:
            pass

def espiral(n):
    m = [[0]*n for _ in range(n)]
    num = 1
    top, bottom = 0, n-1
    left, right = 0, n-1

    while num <= n*n:
        for j in range(left, right+1):
            m[top][j] = num; num += 1
        top += 1
        for i in range(top, bottom+1):
            m[i][right] = num; num += 1
        right -= 1
        if top <= bottom:
            for j in range(right, left-1, -1):
                m[bottom][j] = num; num += 1
            bottom -= 1
        if left <= right:
            for i in range(bottom, top-1, -1):
                m[i][left] = num; num += 1
            left += 1
    return m

def imprimir(m):
    for f in m:
        for x in f:
            print(f"{x:4}", end="")
        print()

n = leer()
matriz = espiral(n)
imprimir(matriz)