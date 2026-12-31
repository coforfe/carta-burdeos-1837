"""Escribe la clave y la lectura entre las marcas de los README y de las dos lecturas. Uso: python3 -I analisis/generar_textos.py .
La regla sale de analisis/tabla_v1.py y los números de palabra, de analisis/tabla_v2.py; el texto, de transcripcion/lectura_pasajes.tsv; las casillas vistas, de las tres transcripciones."""
import importlib.util, re, sys
from pathlib import Path
R = Path(sys.argv[1]); s = importlib.util.spec_from_file_location("t", R/"analisis/tabla_v2.py"); m = importlib.util.module_from_spec(s); sys.dont_write_bytecode = True; s.loader.exec_module(m)
A = m.A; vis = set()
for f, c in (("img62_revision", 1), ("img63_consenso", 1), ("img28-29_toulouse", 0)):
    for l in (R/f"transcripcion/{f}.txt").read_text(encoding="utf8").splitlines():
        if l and l[0] != "#": vis |= {x for x in l.split(" | ")[c].split() if "?" not in x}
def cel(x): return f"**{x}**" if x in vis else x
filas = [[str(75+i) for i in range(25)], [str(101+i) for i in range(25)], [str(551+i) for i in range(25)], [A[(i+5) % 25] for i in range(25)]]
n = sum(x in vis for f in filas for x in f)
def clave(es):
    c = ["Letra", "1.ª", "2.ª", "3.ª", "4.ª"] if es else ["Letter", "1st", "2nd", "3rd", "4th"]
    def med(i): return [f"**{A[i]}**"]+[cel(f[i]) for f in filas] if i < 25 else [""]*5
    o = ["| "+" | ".join(c+c)+" |", "|"+":---:|"*10]+["| "+" | ".join(med(i)+med(i+13))+" |" for i in range(13)]+[""]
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

# renglón a renglón: signos, salida de la tabla sin tocar y lectura
def salida(b):
    o = ""
    for x in b.split():
        v = None if x == "[?]" else m.T.get(x.rstrip("?"))
        o += "¿" if x == "[?]" else (v if v is not None and len(v) < 2 else f"[{v or x}]")+("?" if x[-1] == "?" else "")
    return o
L = [l.split("\t") for l in (R/"transcripcion/lectura_renglones.tsv").read_text(encoding="utf8").splitlines()]
S = {}
for h, f in (("cara", "img62_revision"), ("vuelta", "img63_consenso")):
    for l in (R/f"transcripcion/{f}.txt").read_text(encoding="utf8").splitlines():
        if l and l[0] != "#": S[h, l.split(" | ")[0]] = l.split(" | ")[1]
assert set(S) == {(h, k) for h, k, _ in L}
o = ["# Line by line · Renglón a renglón", "", "`{x}` = letter the key does not give, supplied or changed · letra que la tabla no da, puesta o cambiada. `{-x}` = letter left out · letra que sobra. `[?x]` = doubtful · dudosa. `[...]` = not read · sin leer. `[…]` in the key output = word number, or sign in doubt between two · número de palabra, o signo en duda entre dos. `i_` = i̲. `?` = doubtful sign · signo dudoso. `¿` = undecided sign · signo sin decidir.", "", "| Side | Line | Cipher | Key output | Reading |", "|:---:|:---:|:---|:---|:---|"]
o += [f"| {'62' if h == 'cara' else '63'} | {k} | `{S[h, k]}` | `{salida(S[h, k])}` | {t} |" for h, k, t in L]
(R/"resultados/renglones.md").write_text("\n".join(o)+"\n", encoding="utf8"); print("renglones:", len(L))
