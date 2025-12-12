def normalizar(lista, modo):
    nueva = lista[:]
    if modo == "minmax":
        mn = min(lista)
        mx = max(lista)
        d = mx - mn
        if d == 0:
            return [0]*len(lista)
        return [(x - mn) / d for x in lista]

    elif modo == "zscore":
        n = len(lista)
        media = sum(lista) / n
        desv = (sum((x - media)**2 for x in lista) / n)**0.5
        if desv == 0:
            return [0]*len(lista)
        return [(x - media) / desv for x in lista]

    elif modo == "unit":
        norma = sum(x*x for x in lista)**0.5
        if norma == 0:
            return [0]*len(lista)
        return [x / norma for x in lista]

    else:
        return None

valores = [10, 20, 30]
print(normalizar(valores, "minmax"))
print(normalizar(valores, "zscore"))
print(normalizar(valores, "unit"))
print("Original:", valores)