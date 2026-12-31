"""Prueba 2: tabla v1 cerrada contra el descifrado de 1837. Uso: python3 -I analisis/prueba_2.py ."""
import importlib.util, random, re, sys, unicodedata
import numpy as np
from pathlib import Path
R = Path(sys.argv[1]); sys.dont_write_bytecode = True
def tabla(n):
    s = importlib.util.spec_from_file_location(n, R/f"analisis/{n}.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def limpia(t):
    t = unicodedata.normalize("NFD", t.lower().replace("œ", "oe")); return re.sub("[^a-z]", "", "".join(c for c in t if not unicodedata.combining(c))).replace("j", "i")
def filas(f): return [l.split(" | ") for l in (R/f).read_text(encoding="utf8").splitlines() if l and l[0] != "#"]
signos = [x for k, b in filas("transcripcion/img62_revision.txt") if k[0] != "E" for x in b.split()]+[x for k, b in filas("transcripcion/img63_consenso.txt") for x in b.split()]
def salida(T): return "".join(limpia(T.get(x.split("?")[0] if x[0] != "[" else x, "")) for x in signos)
D = limpia(" ".join(b for k, b in filas("transcripcion/img49-50_descifrado_1837.txt") if not k.endswith("margen")).replace("S. M.", "sa majesté").replace("donation*", "donation"))
def alinea(a, b, camino=False):
    n, m = len(a), len(b); P = [list(range(m+1))]
    for i in range(1, n+1):
        f = [i]; q = P[-1]; c = a[i-1]
        for j in range(1, m+1): f.append(min(q[j]+1, f[j-1]+1, q[j-1]+(c != b[j-1])))
        P.append(f)
    i, j, o = n, m, []
    while i or j:
        if i and j and P[i][j] == P[i-1][j-1]+(a[i-1] != b[j-1]): o.append((a[i-1], b[j-1])); i -= 1; j -= 1
        elif i and P[i][j] == P[i-1][j]+1: o.append((a[i-1], "")); i -= 1
        else: o.append(("", b[j-1])); j -= 1
    o.reverse(); return sum(x == y for x, y in o)/m, o
m1, m2 = tabla("tabla_v1"), tabla("tabla_v2")
p1, o1 = alinea(salida(m1.T), D); p2, o2 = alinea(salida(m2.T), D)
print(f"letras del descifrado: {len(D)}; de la tabla v1: {len(salida(m1.T))}")
def parecidos(L, b):      # la misma medida para muchas salidas de igual longitud a la vez: mínima distancia y, a igualdad, más letras iguales
    M = np.array([[ord(c) for c in a] for a in L]).T; m = len(b); K = 100000; B = [ord(c) for c in b]
    q = [np.full(len(L), j*K, dtype=np.int64) for j in range(m+1)]
    for i in range(M.shape[0]):
        f = [np.full(len(L), (i+1)*K, dtype=np.int64)]
        for j in range(1, m+1):
            ig = M[i] == B[j-1]; f.append(np.minimum(np.minimum(q[j], f[j-1])+K, q[j-1]+np.where(ig, -1, K)))
        q = f
    return ((-q[m]) % K)/m
rng = random.Random(18370002); k = [x for x, v in m1.T.items() if len(v) == 1 and v.isalpha()]; S = [salida(m1.T)]
for _ in range(1000):
    l = sorted(set("abcdefghiklmnopqrstuvwxyz")); q = l[:]; rng.shuffle(q); w = dict(zip(l, q)); T = dict(m1.T); T.update({x: w[m1.T[x]] for x in k}); S.append(salida(T))
r = parecidos(S, D); p1, r = float(r[0]), [float(x) for x in r[1:]]; p2 = float(parecidos([salida(m2.T)], D)[0])
print(f"parecido de la tabla v1, cerrada antes del hallazgo: {p1:.4f}"); print(f"parecido de la tabla v2 (solo descriptivo): {p2:.4f}")
print(f"1.000 barajadas: media {sum(r)/1000:.4f}, mejor {max(r):.4f}; llegan a la tabla: {sum(x >= p1 for x in r)}")
print("\nTramos distintos (tabla v2 / descifrado), con seis letras de contexto:")
i = 0
while i < len(o2):
    if o2[i][0] == o2[i][1]: i += 1; continue
    j = i; g = 0
    while j < len(o2) and g < 3: g = 0 if o2[j][0] != o2[j][1] else g+1; j += 1
    j -= g; print(f"…{''.join(y for _, y in o2[max(0, i-6):i])} | {''.join(x for x, _ in o2[i:j]) or '—'} / {''.join(y for _, y in o2[i:j]) or '—'}"); i = j
