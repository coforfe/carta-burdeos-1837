"""Escribe la clave y la lectura entre las marcas de los README y de las dos lecturas. Uso: python3 -I analisis/generar_textos.py .
La tabla sale de analisis/tabla_v1.py; el texto, de transcripcion/lectura_pasajes.tsv; las casillas vistas, de las tres transcripciones."""
import importlib.util, re, sys
from pathlib import Path
R = Path(sys.argv[1]); s = importlib.util.spec_from_file_location("t", R/"analisis/tabla_v1.py"); m = importlib.util.module_from_spec(s); sys.dont_write_bytecode = True; s.loader.exec_module(m)
A = m.A; vis = set()
for f, c in (("img62_revision", 1), ("img63", 1), ("img28-29_toulouse", 0)):
    for l in (R/f"transcripcion/{f}.txt").read_text(encoding="utf8").splitlines():
        if l and l[0] != "#": vis |= {x for x in l.split(" | ")[c].split() if not x.endswith("?") and x != "[?]"}
def cel(x): return f"**{x}**" if x in vis else x
filas = [[str(75+i) for i in range(25)], [str(101+i) for i in range(25)], [str(551+i) for i in range(25)], [A[(i+5) % 25] for i in range(25)]]
n = sum(x in vis for f in filas for x in f)
def clave(es):
    nom = ["Primera serie", "Segunda serie", "Tercera serie", "Letra corrida"] if es else ["First run", "Second run", "Third run", "Shifted letter"]
    o = []
    for a, b in ((0, 13), (13, 25)):
        o += [f"| {'Letra' if es else 'Letter'} | " + " | ".join(A[a:b]) + " |", "|:---|" + ":---:|"*(b-a)]
        o += [f"| {q} | " + " | ".join(cel(x) for x in f[a:b]) + " |" for q, f in zip(nom, filas)] + [""]
    o.append(f"*En negrita, las {n} casillas de 100 que se han visto en las dos cartas. Las demás salen de la regla.*" if es else f"*In bold, the {n} boxes out of 100 seen in the two letters. The rest come from the rule.*")
    return "\n".join(o)
P = [l.split("\t") for l in (R/"transcripcion/lectura_pasajes.tsv").read_text(encoding="utf8").splitlines()[1:]]
def texto(es):
    c = ["| Francés (original) | Español | Inglés |", "|:---|:---|:---|"] if es else ["| French (original) | English | Spanish |", "|:---|:---|:---|"]
    return "\n".join(c+[f"| {f} | {e if es else i} | {i if es else e} |" for _, f, e, i in P])
for f, es in (("README.md", 0), ("README.es.md", 1), ("lectura_burdeos_1837.md", 1), ("lectura_burdeos_1837.en.md", 0)):
    p = R/f; t = p.read_text(encoding="utf8"); k = 0
    for marca, cuerpo in (("clave", clave(es)), ("texto", texto(es))):
        t, q = re.subn(f"<!-- {marca} -->.*?<!-- /{marca} -->", lambda _: f"<!-- {marca} -->\n{cuerpo}\n<!-- /{marca} -->", t, flags=re.S); k += q
    p.write_text(t, encoding="utf8"); print(f, k, "bloques")
print("casillas vistas:", n, "de 100")
