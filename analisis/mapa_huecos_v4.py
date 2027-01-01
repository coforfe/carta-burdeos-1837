"""Empareja, renglón a renglón, los signos del consenso (cara y vuelta) con las letras de la lectura y guarda, para cada palabra no segura de palabras_v3.tsv, sus signos. Uso: python3 -I analisis/mapa_huecos_v4.py . <salida.json>"""
import sys, re, unicodedata, importlib.util, pathlib
R = pathlib.Path(sys.argv[1])
s = importlib.util.spec_from_file_location("t", R/"analisis/tabla_v2.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
norm = lambda x: re.sub(r"[^a-z]", "", unicodedata.normalize("NFD", x.lower()).replace("œ", "oe")).replace("j", "i")
def lee(p):
    return [(l.split("|",1)[0].strip(), l.split("|",1)[1].split()) for l in (R/p).read_text(encoding="utf-8").splitlines() if "|" in l and not l.startswith("#")]
SG = {("cara", n): v for n, v in lee("transcripcion/img62_consenso.txt")}
SG.update({("vuelta", n): v for n, v in lee("transcripcion/img63_consenso.txt")})
LR = [l.split("\t") for l in (R/"transcripcion/lectura_renglones.tsv").read_text(encoding="utf-8").splitlines() if l.strip()]
W = [l.split("\t") for l in (R/"resultados/palabras_v3.tsv").read_text(encoding="utf-8").splitlines()[2:]]
# letras de la lectura con su palabra
wl = [(ch, i) for i, w in enumerate(W) for ch in norm(w[1])]
def limpia(t):
    t = t.replace("qu'po{-o}", "qu'{re}po{-o}"); t = re.sub(r"\{-[^}]*\}", "", t); t = t.replace("[...]", ""); t = unicodedata.normalize("NFC", t).replace("i\u0332", "i")
    return norm(t)
val = lambda x: m.T.get(x.split("?")[0].strip("[]"))
k = 0; PAL = {}
for pag, n, txt in LR:
    lets = limpia(txt); ref = wl[k:k+len(lets)]
    if "".join(c for c, _ in ref) != lets: print("DESCUADRE", pag, n, lets, "".join(c for c, _ in ref)); 
    k += len(lets)
    sg = SG.get((pag, n), [])
    a = []  # (letra, índice de signo)
    for j, x in enumerate(sg):
        for ch in norm(val(x) or ""): a.append((ch, j))
    # alineamiento global
    N, M = len(a), len(ref); S = [[0]*(M+1) for _ in range(N+1)]
    for i in range(1, N+1): S[i][0] = -i
    for j in range(1, M+1): S[0][j] = -j
    for i in range(1, N+1):
        for j in range(1, M+1):
            S[i][j] = max(S[i-1][j-1] + (2 if a[i-1][0] == ref[j-1][0] else -1), S[i-1][j]-1, S[i][j-1]-1)
    i, j = N, M; par = []
    while i or j:
        if i and j and S[i][j] == S[i-1][j-1] + (2 if a[i-1][0] == ref[j-1][0] else -1): par.append((i-1, j-1)); i -= 1; j -= 1
        elif i and S[i][j] == S[i-1][j]-1: par.append((i-1, None)); i -= 1
        else: par.append((None, j-1)); j -= 1
    par.reverse(); ult = ref[0][1] if ref else None
    for ia, jr in par:
        w = ref[jr][1] if jr is not None else ult
        if jr is not None: ult = ref[jr][1]
        if w is None: continue
        d = PAL.setdefault(w, [])
        if ia is None: d.append((f"{pag[0].upper()}{n}", "—", "", ref[jr][0], "falta"))
        else:
            ch, js = a[ia]; x = sg[js]; loc = f"{pag[0].upper()}{n}.{js+1}"
            d.append((loc, x, ch, ref[jr][0] if jr is not None else "", "ok" if jr is not None and ch == ref[jr][0] and "?" not in x else ("duda" if jr is not None and ch == ref[jr][0] else ("sobra" if jr is None else "cambia"))))
print(k, len(wl))
import json
out = []
for i, w in enumerate(W):
    if w[2] == "=": continue
    fil = PAL.get(i, [])
    prob = [f for f in fil if f[4] != "ok"]
    out.append({"n": i+1, "estado": w[2], "lectura": w[1], "tabla": w[0], "signos": fil})
    print(i+1, w[2], w[1], "|", " ".join(f"{a}:{b}" for a, b, *_ in fil), "||", "; ".join(f"{a} {b}={c}->{d} {e}" for a, b, c, d, e in prob))
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=0)
