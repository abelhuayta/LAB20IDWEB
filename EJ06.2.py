import numpy as np

def normalizar_np(lista, modo):
    v = np.array(lista, dtype=float)

    if modo == "minmax":
        mn = v.min()
        mx = v.max()
        d = mx - mn
        if d == 0:
            return np.zeros_like(v)
        return (v - mn) / d

    elif modo == "zscore":
        media = v.mean()
        desv = v.std()
        if desv == 0:
            return np.zeros_like(v)
        return (v - media) / desv

    elif modo == "unit":
        norma = np.linalg.norm(v)
        if norma == 0:
            return np.zeros_like(v)
        return v / norma

    else:
        return None

valores = [10, 20, 30]
print(normalizar_np(valores, "minmax"))
print(normalizar_np(valores, "zscore"))
print(normalizar_np(valores, "unit"))
print("Original:", valores)
