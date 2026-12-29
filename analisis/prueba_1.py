"""Prueba 1: tabla v1 (cerrada con la cara) aplicada a la vuelta. python3 -I analisis/prueba_1.py . <texto_frances.html>
Modelo de lengua: pares de letras de un texto francés que ya estaba en el equipo (una licencia de macOS; francés actual), sin espacios ni acentos."""
import html, importlib.util, math, random, re, sys, unicodedata
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]); SEED = 18370001; N = 1000
s = importlib.util.spec_from_file_location("t", R/"analisis/tabla_v1.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); T = m.T
def filas(p): return [(l.split(" | ")[0], l.split(" | ")[1].split()) for l in (R/p).read_text(encoding="utf8").splitlines() if l and l[0] != "#"]
S, L = filas("transcripcion/img63.txt"), filas("resultados/lectura_alineada_img63.txt")
tot = val = let = ok = 0; mal = []
for (k, a), (k2, b) in zip(S, L):
    assert k == k2 and len(a) == len(b), (k, len(a), len(b))
    for x, y in zip(a, b):
        tot += 1; v = T.get(x.rstrip("?")) if x != "[?]" else None; val += v is not None
        if v and len(v) == 1 and v.isalpha():
            let += 1
            if v == y or (v == "i" and y == "j"): ok += 1
            else: mal.append(f"{k}:{x}={v}/{y}")
print(f"signos {tot}; con valor {val} ({100*val/tot:.1f} %; se pedía 90)")
print(f"letras {let}; coinciden con la lectura {ok} ({100*ok/let:.1f} %; se pedía 85)")
print("no coinciden:", " ".join(mal))
tx = html.unescape(re.sub(r"<style.*?</style>|<[^>]+>", " ", Path(sys.argv[2]).read_text(encoding="utf8", errors="ignore"), flags=re.S))
tx = re.sub("[^a-z]", "", unicodedata.normalize("NFD", tx.lower()).replace("œ", "oe")).replace("j", "i")
A = "abcdefghiklmnopqrstuvwxyz"; c2 = Counter(zip(tx, tx[1:])); c1 = Counter(tx[:-1])
P = {(a, b): math.log((c2[a, b]+0.5)/(c1[a]+12.5)) for a in A for b in A}
cl = [k for k in T if len(T[k]) == 1 and T[k].isalpha()]
usados = sorted({x.rstrip("?") for _, a in S for x in a} & set(cl))
def nota(t):
    s = n = 0
    for _, a in S:
        w = [t.get(x.rstrip("?")) if x != "[?]" else None for x in a]; w = [v if v and v in A else None for v in w]
        for p, q in zip(w, w[1:]):
            if p and q: s += P[p, q]; n += 1
    return s/n
r = nota({k: T[k] for k in cl}); g = random.Random(SEED); B = []
for _ in range(N):
    v = [T[k] for k in cl]; g.shuffle(v); B.append(nota(dict(zip(cl, v))))
mu = sum(B)/N; sd = (sum((b-mu)**2 for b in B)/N)**.5
print(f"texto francés: {len(tx)} letras; signos distintos usados: {len(usados)}")
print(f"parecido con el francés: tabla {r:.3f}; barajadas media {mu:.3f}, máxima {max(B):.3f}, desviación {sd:.3f}; iguales o mejores: {sum(b >= r for b in B)} de {N}")
