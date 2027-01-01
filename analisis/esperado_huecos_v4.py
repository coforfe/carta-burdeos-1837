"""Para cada sitio dudoso o que no da la letra de la lectura, escribe el signo que se espera ver. Uso: python3 -I analisis/esperado_huecos_v4.py . <huecos.json> > resultados/huecos_v4_esperado.tsv"""
import sys, json, importlib.util, pathlib, re
R = pathlib.Path(sys.argv[1])
s = importlib.util.spec_from_file_location("t", R/"analisis/tabla_v2.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
H = json.load(open(sys.argv[2]))
inv = {}
for k, v in m.T.items():
    if len(v) == 1: inv.setdefault(v, []).append(k)
def lev(a, b):
    d = list(range(len(b)+1))
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, y in enumerate(b, 1): p, d[j] = d[j], min(d[j]+1, d[j-1]+1, p+(x != y))
    return d[-1]
rows = []
for h in H:
    for loc, x, ch, exp, st in h["signos"]:
        if st == "ok": continue
        alts = [a for a in x.split("?") if a]
        if st == "duda":
            buen = [a for a in alts if m.T.get(a, "") and re.sub("[^a-z]", "", m.T[a].lower().replace("j","i")).startswith(exp) or (m.T.get(a) or "").startswith("(")]
            esp = buen[0] if buen else alts[0]; mirar = f"que sea {esp}" + (f" y no {' ni '.join(a for a in alts if a != esp)}" if len(alts) > 1 else " (copiado con duda)")
        elif st == "cambia":
            c = sorted(inv.get(exp, []), key=lambda a: (lev(a, x), a)); esp = c[0] if c else "?"
            mirar = f"¿{esp} en vez de {x}? (otros con «{exp}»: {', '.join(c[1:])})"
        elif st == "falta":
            esp = "/".join(sorted(inv.get(exp, []), key=lambda a: (len(a), a))); mirar = f"¿hay un signo de «{exp}» que no copió nadie? ({esp})"
        else:
            mirar = f"¿sobra {x} o es otro signo?"; esp = "—"
        rows.append((h["n"], h["lectura"], h["estado"], loc, x, exp, esp, mirar))
print("n\tpalabra\testado\tsitio\tcopiado\tletra_esperada\tsigno_esperado\tque_mirar")
for r in rows: print(*r, sep="\t")
