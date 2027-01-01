"""Coteja las dos copias de la cara (imagen 62), signo a signo. No decide nada: solo cuenta y lista las diferencias.
Uso: python3 -I analisis/cotejo_img62.py ."""
import sys, difflib, pathlib
R = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
def lee(p):
    d = {}
    for l in (R/p).read_text(encoding="utf-8").splitlines():
        if l.startswith("#") or "|" not in l: continue
        n, t = l.split("|", 1); d[n.strip()] = ["f" if x == "/" else x for x in t.split()]   # B escribe «/» el trazo largo inclinado que A copió como «f»: el mismo signo, otra notación
    return d
op_ = lambda s: [o for o in s.split("?") if o and not o.startswith("[")]      # "91?90" = duda entre 91 y 90
base = lambda s: (op_(s) or [s])[0]
dudoso = lambda s: "?" in s or s.startswith("[")
A, B = lee("transcripcion/img62_revision.txt"), lee("transcripcion/img62_B.txt")
filas, c = [], dict(iguales=0, iguales_firmes=0, distintos=0, solo_A=0, solo_B=0)
for n in sorted(A, key=lambda k: (k[0] != "E", int(k.lstrip("E")))):
    a, b = A[n], B.get(n, [])
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [base(x) for x in a], [base(x) for x in b], autojunk=False).get_opcodes():
        if op == "equal":
            for k in range(i2-i1):
                x, y = a[i1+k], b[j1+k]; c["iguales"] += 1
                if not (dudoso(x) or dudoso(y)): c["iguales_firmes"] += 1
                else: filas.append((n, i1+k+1, x, y, "igual, con duda"))
        else:
            x, y = a[i1:i2], b[j1:j2]
            for k in range(max(len(x), len(y))):
                p, q = (x[k] if k < len(x) else "—"), (y[k] if k < len(y) else "—")
                c["solo_A" if q == "—" else "solo_B" if p == "—" else "distintos"] += 1
                filas.append((n, i1+k+1, p, q, "la otra opción coincide" if set(op_(p)) & set(op_(q)) else "distinto"))
tot = c["iguales"] + c["distintos"] + c["solo_A"] + c["solo_B"]
print("Signos alineados:", tot, "| iguales:", c["iguales"], f"({100*c['iguales']/tot:.1f} %)", "| de ellos sin duda en ninguna:", c["iguales_firmes"], "| distintos:", c["distintos"], "| solo A:", c["solo_A"], "| solo B:", c["solo_B"])
print("renglón\tpuesto\tcopia A\tcopia B\tqué pasa")
for f in filas: print(*f, sep="\t")
