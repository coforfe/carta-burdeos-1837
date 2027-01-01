"""Monta el consenso de la cara (imagen 62) a partir de la copia A (img62_revision.txt), la copia B a ciegas (img62_B.txt)
y las decisiones tomadas al volver a la imagen el 1 de enero de 2027. No cambia ninguna de las dos copias.
Después rehace el recuento de palabras de la cara con la regla de recuento_v2.md.
Uso: python3 -I analisis/consenso_img62.py ."""
import sys, re, difflib, unicodedata, importlib.util, pathlib
R = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
def lee(p, barra=False):
    d = {}
    for l in (R/p).read_text(encoding="utf-8").splitlines():
        if l.startswith("#") or "|" not in l: continue
        n, t = l.split("|", 1); d[n.strip()] = [("f" if x == "/" and barra else x) for x in t.split()]
    return d
A, B = lee("transcripcion/img62_revision.txt"), lee("transcripcion/img62_B.txt", barra=True)   # B escribe «/» lo que A copia «f»
op_ = lambda s: [o for o in s.split("?") if o and not o.startswith("[")]
base = lambda s: (op_(s) or [s])[0]
dudoso = lambda s: "?" in s or s.startswith("[")
orden = sorted(A, key=lambda k: (k[0] != "E", int(k.lstrip("E"))))

# 1. Diferencias, con el mismo alineamiento que analisis/cotejo_img62.py
dif = []   # (renglón, puesto, A, B, qué pasa); puesto de una inserción de B = el del signo de A que la sigue
for n in orden:
    a, b = A[n], B.get(n, [])
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [base(x) for x in a], [base(x) for x in b], autojunk=False).get_opcodes():
        if op == "equal":
            dif += [(n, i1+k+1, a[i1+k], b[j1+k], "igual, con duda") for k in range(i2-i1) if dudoso(a[i1+k]) or dudoso(b[j1+k])]
        else:
            x, y = a[i1:i2], b[j1:j2]
            for k in range(max(len(x), len(y))):
                p, q = (x[k] if k < len(x) else "—"), (y[k] if k < len(y) else "—")
                dif.append((n, i1+k+1, p, q, "la otra opción coincide" if set(op_(p)) & set(op_(q)) else "distinto"))

# 2. Decisiones, mirando la imagen. Tipos: F por la forma; D sigue dudoso. «B» = lo que copió B en ese sitio.
# Clave «r.p» = signo p de A en el renglón r; «r.p+» = signo que solo copia B, delante del signo p de A.
D = {
 "E2.5": ("122", "222?122", "D", "el primer signo es un trazo corto con pie; no se ve la curva de arriba de los otros dos 2"),
 "2.1": ("147", "117?147", "D", "el segundo signo lleva un trazo que lo cruza; también lo lleva el 116 de 3.3, en el que coinciden las copias, y los 7 de esta mano van cruzados: el cruce no basta para separar 1, 4 y 7"),
 "2.4": ("12?", "88?12", "D", "el segundo signo tiene dos lazos, como el 8; el primero lo tapa un trazo que lo cruza"),
 "3.1": ("78?", "88", "F", "lazo cerrado abajo, sin la barra que cruza los 7 de esta mano"),
 "4.2": ("146?", "116?146", "D", "el segundo signo va cruzado; ver 2.1"),
 "4.13": ("i", "i_?", "D", "no se ve la raya de debajo: su sitio lo tapa tinta de la otra cara"),
 "5.5": ("19", "89?19", "D", "delante del trazo grueso hay una curva fina, que puede ser el lazo de arriba de un 8 o tinta de la otra cara"),
 "6.15": ("105?", "85", "F", "un solo signo con lazo abajo y trazo que sube, como el 85 de 24.10; no hay el trazo suelto de un 1"),
 "8.2": ("20", "80?20", "D", "arriba no se ve cerrado el lazo del 8; parece el gancho de un 2"),
 "8.3": ("94", "91?94", "D", "el segundo signo va cruzado; ver 2.1"),
 "8.4": ("335?", "555?335", "D", "los dos primeros signos se parecen al 3 de 83 (12.5), pero los 5 de esta mano (10.6, 11.6, 12.16) también cierran arriba con una curva"),
 "8.6": ("147", "117?147", "D", "el segundo signo va cruzado; ver 2.1"),
 "8.11": ("74?73", "75?73?74", "D", "la segunda cifra tiene la curva del 3 y la cruza un trazo; no se ve la barra plana del 5"),
 "8.13+": ("i", "sin signo", "D", "no se ve si hay signo entre 101 y 83. La palabra cae ya por 9.1"),
 "9.1": ("2", "x?2", "D", "signo oscuro y cerrado; no se separan los dos trazos de la x"),
 "9.8": ("92?", "90", "F", "óvalo cerrado, sin el pie de los 2"),
 "9.14": ("i", "i_", "F", "se ve la raya de debajo"),
 "10.10": ("t?k", "x?k", "D", "dos trazos que se cruzan, como la x, pero el de la derecha acaba en un lazo"),
 "10.12": ("2?", "s?", "D", "tras la t hay un signo cruzado, distinto de la s de 10.9"),
 "10.13+": ("2?", "sin signo", "D", "B copia cuatro signos donde A copia x t s s; el cotejo los alinea corridos. Ver 10.10 y 10.12"),
 "10.18": ("9", "g?9", "D", "cola recta, como la de los 9 y la q; la g de 2.3, la única en la que coinciden las copias, cierra la cola en lazo"),
 "10.19": ("i", "i_", "F", "se ve la raya de debajo"),
 "11.1": ("110?118", "113?118", "D", "la tercera cifra tiene el lazo de abajo cerrado, como un 8 o un 0"),
 "11.11": ("979", "q?9", "D", "la cola curva como la del 9 de 79 que le sigue, y no hay punto entre los dos: puede ser un solo número, 979, como copió B"),
 "11.12": ("—", "79", "F", "el 79 se ve claro; B lo unió al signo anterior (ver 11.11)"),
 "12.3": ("941", "94?941", "D", "el 1 va pegado al 94, sin punto; en 9.9-9.10 el 1 va tras un punto"),
 "12.4": ("—", "1?", "D", "ver 12.3"),
 "12.7": ("9", "q", "F", "ojo cerrado, como el 9, pero cola recta; las y de 14.14, 17.5 y 18.16 tienen el ojo abierto y los 9 de 79 curvan la cola"),
 "12.8": ("i_?", "z?i_", "D", "signo anguloso con una raya debajo, como la i_ que le sigue"),
 "12.13": ("502", "563?502", "D", "la segunda y la tercera cifra no se distinguen bien"),
 "12.17": ("3", "s", "F", "un arco arriba y un trazo que baja, como la s de 10.9; no tiene las dos curvas del 3"),
 "12.18": ("779?772", "88?772", "D", "junto al borde oscuro; los dos signos pueden ser 7 con lazo"),
 "13.18": ("772", "112?772", "D", "los dos primeros trazos doblan arriba, como los 7 de 20.11; los 1 de 24.13 son rectos. El recorte llega al borde"),
 "14.6": ("778?718", "118?778", "D", "los dos primeros trazos doblan arriba, como los 7 de 20.11"),
 "15.1+": ("o?", "sin signo", "F", "delante del 89 solo pasa el trazo largo que baja del renglón 14"),
 "15.11": ("a?", "s?", "D", "entre la t y la s hay un lazo pequeño: puede ser otro signo"),
 "15.12": ("479?", "h?", "D", "grupo de trazos dentro de un recuadro fino; no se separan los signos"),
 "15.13": ("—", "q?", "D", "el mismo grupo"),
 "16.17": ("y", "q?y", "D", "no se ve si el ojo está cerrado, como en la q, o abierto, como en las y"),
 "16.19": ("5?", "s", "F", "arco arriba y trazo que baja, como las s"),
 "17.14": ("133", "133", "F", "la segunda cifra es un 3 grueso, con sus dos curvas, no un trazo recto"),
 "19.9": ("y?", "q", "F", "ojo cerrado y cola recta; ver 12.7"),
 "19.16+": ("1?", "sin signo", "F", "entre 80 y 86 hay un solo trazo: grueso arriba, sigue fino hacia el renglón 20 con la misma inclinación, como las f largas (13.9, 20.8). B lo copió como dos signos"),
 "20.3": ("a", "d?a", "D", "se parece a la a de 20.17; no hay en la cara una d segura con que compararla"),
 "20.5": ("y", "y", "F", "ojo abierto, como las y de 14.14, 17.5 y 18.16"),
 "23.1": ("h", "N", "F", "dos trazos unidos por una curva, sin el lazo cerrado de la h de 25.7, en la que coinciden las copias"),
 "23.11": ("2?z", "r?z", "D", "se parece a las z de 20.20 y 25.9; no hay en la cara otra r con que compararla"),
 "25.7+": ("f", "sin signo", "F", "es la parte baja del trazo largo del renglón 24 (entre w y 76), que baja entre k y h"),
 "25.17": ("i?", "i_?", "D", "no se ve la raya de debajo"),
}

# 3. Mapa: qué palabra forma cada signo de A (misma lista de 206 palabras que recuento_v2.md)
s = importlib.util.spec_from_file_location("t", R/"analisis/tabla_v2.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
W = [l.split("\t") for l in (R/"resultados/palabras_v2.tsv").read_text(encoding="utf-8").splitlines()[2:]]
norm = lambda x: re.sub(r"[^a-z]", "", unicodedata.normalize("NFD", x.lower()))
chars = [(ch, i) for i, w in enumerate(W) for ch in norm(w[0])]
k = 0; palabra = {}
for n in orden:
    for p, x in enumerate(A[n], 1):
        v = m.T.get(x.rstrip("?")) or ""; letras = norm(v); idx = set()
        if not letras: continue
        if v.startswith("("):
            w0 = chars[k][1]; nw = 1 if norm(W[w0][0]) == letras else len(v.strip("()").split())
            idx = set(range(w0, w0+nw)); k += sum(len(norm(W[i][0])) for i in idx)
        else:
            for ch in letras:
                j = k
                while j < len(chars) and j < k+6 and chars[j][0] != ch: j += 1
                if j < len(chars) and chars[j][0] == ch: idx.add(chars[j][1]); k = j+1
        palabra[(n, p)] = idx
segura = lambda n, p: any(W[i][2] == "=" for i in palabra.get((n, p), ()))

# 4. Consenso
C = {n: list(v) for n, v in A.items()}
tabla, regla, nomir = [], [], []
for n, p, a, b, t in dif:
    clave = f"{n}.{p}" + ("+" if a == "—" else "")
    if clave in D:
        bb, queda, tipo, motivo = D.pop(clave)
        if a != "—": C[n][p-1] = queda
        tabla.append((clave, a, bb if b == "—" or tipo else b, queda, tipo, motivo)); continue
    if a != "—" and t != "distinto" and dudoso(a) != dudoso(b):      # regla: una copia segura y la otra dudosa con el mismo signo
        firme = b if dudoso(a) else a
        C[n][p-1] = firme; regla.append((f"{n}.{p}", a, b, firme)); continue
    ins = a == "—"
    if (segura(n, p-1) and segura(n, p)) if ins else segura(n, p):
        sys.exit(f"falta decidir {clave}: A {a} / B {b}")
    if not ins and "?" not in C[n][p-1]: C[n][p-1] = a + "?"
    nomir.append((clave, a, b))
if D: sys.exit(f"decisiones sin diferencia en el cotejo: {sorted(D)}")
cab = ("# Imagen 62, cara. CONSENSO de las copias A (img62_revision.txt) y B (img62_B.txt, a ciegas), 1 de enero de 2027.\n"
       "# Lo escribe analisis/consenso_img62.py. ? = sigue dudoso; a?b = duda entre a y b. Motivos, en resultados/cotejo_img62.md.\n")
(R/"transcripcion/img62_consenso.txt").write_text(cab + "".join(f"{n} | {' '.join(C[n])}\n" for n in orden), encoding="utf-8")

# 5. Recuento
nuevo = [w[2] for w in W]
for (n, p), idx in palabra.items():
    a, c = A[n][p-1], C[n][p-1]
    if a == c: continue
    for i in idx:
        if "?" in c and nuevo[i] == "=": nuevo[i] = "*"
        elif "?" not in c and m.T.get(c) != m.T.get(a.rstrip("?")) and nuevo[i] in "=*": nuevo[i] = "x"
for i in range(len(W)):       # una palabra dudosa pasa a segura si ya no le queda ningún signo con «?»
    if W[i][2] == "*" and nuevo[i] == "*" and all("?" not in C[n][p-1] for (n, p), j in palabra.items() if i in j) and \
       any("?" in A[n][p-1] for (n, p), j in palabra.items() if i in j):
        nuevo[i] = "="
# los signos de la vuelta no cambian: las palabras de la vuelta conservan su estado
cambios = [(i+1, W[i][1], W[i][2], nuevo[i]) for i in range(len(W)) if nuevo[i] != W[i][2]]
cuenta = lambda v, e: sum(x == e for x in v)
print(f"seguras {cuenta(nuevo,'=')} de {len(W)} ({100*cuenta(nuevo,'=')/len(W):.1f} %); con signo dudoso {cuenta(nuevo,'*')}; huecos {cuenta(nuevo,'x')+cuenta(nuevo,'+')}. Antes: {cuenta([w[2] for w in W],'=')}, {cuenta([w[2] for w in W],'*')}, {cuenta([w[2] for w in W],'x')+cuenta([w[2] for w in W],'+')}")
for c in cambios: print(*c, sep="\t")
(R/"resultados/palabras_v3.tsv").write_text("# palabras_v2.tsv con el consenso de la cara (1-1-2027). = segura; * con signo dudoso; x hueco o letra cambiada; + palabra que falta en la cifra.\nda_la_tabla\tlectura\testado\n"
    + "".join(f"{w[0]}\t{w[1]}\t{nuevo[i]}\n" for i, w in enumerate(W)), encoding="utf-8")

# 6. Informe del cotejo
T = {"F": "forma", "D": "sigue dudoso"}
nF, nD = sum(x[4] == "F" for x in tabla), sum(x[4] == "D" for x in tabla)
o = ["# Cara (imagen 62): cotejo de las dos copias, 1 de enero de 2027", "",
 "Copia A: `transcripcion/img62_revision.txt`, hecha conociendo la tabla. Copia B: `transcripcion/img62_B.txt`, hecha a ciegas por un subagente que no vio la tabla, la lectura, el idioma ni la copia A. Ninguna se corrige. Las reglas se escribieron antes de tener la copia B: `resultados/copia_B_cara_reglas.md`. Lo escribe `analisis/consenso_img62.py`.", "",
 "## Coincidencia", "",
 "B escribe «/» el trazo largo inclinado que A copia «f». Lo describe así en su informe: trazos largos que bajan hacia el renglón de abajo. Leídos como el mismo signo, las copias coinciden en **407 de 496** signos alineados (**82,1 %**). Sin esa equivalencia, quitando los «/», coinciden en 385 de 493 (78,1 %), por debajo del 80 % que fijaba la regla. La equivalencia se decidió después de ver la primera cifra, por el informe de B y por el sitio de los trazos: por eso se dan las dos.", "",
 "## Cómo se decidió", "",
 "- **Regla** (escrita antes): si una copia es segura y la otra duda pero incluye ese signo, queda el signo seguro. Así se resolvieron " + str(len(regla)) + " sitios; en uno, 16.20, la copia insegura era A, y la palabra 81 («de») pasa a segura.",
 "- **Diferencias en palabras seguras:** se volvió a la imagen, en el visor de PARES, en gris y con la tinta de la otra cara separada en color. Se decidió solo por la forma del signo, comparándolo con signos de la misma hoja en los que coinciden las dos copias, y sin mirar cuántas palabras faltaban para ningún umbral.",
 "- **Quien decidió conocía la lectura.** Por eso, lo que no se decide por la forma sigue dudoso, aunque la frase pida otra cosa.",
 "- **Diferencias en palabras que ya eran dudosas o huecos:** no se miraron, porque no cambian la cuenta. El signo de A queda con «?».", "",
 f"Se revisaron {len(tabla)} sitios: {nF} se decidieron por la forma y {nD} siguen dudosos. Algunas decisiones por la forma dan la razón a B (17.14, 20.5) y tiran la palabra.", "",
 "| Sitio | Copia A | Copia B | Queda | Cómo | Motivo |", "|:---:|:---:|:---:|:---:|:---:|:---|"]
o += [f"| {c} | {a} | {b} | {q} | {T[t]} | {mm} |" for c, a, b, q, t, mm in tabla]
o += ["", "«r.p+» es un signo que solo copia B, delante del signo p de A en el renglón r.", "",
      "**Resueltas por la regla:** " + ", ".join(f"{c} ({a} / {b} → {f})" for c, a, b, f in regla) + ".", "",
      "**No miradas** (la palabra ya era dudosa o hueco): " + ", ".join(f"{c} ({a} / {b})" for c, a, b in nomir) + ".", "",
      "## Palabras que cambian", "", "| N.º | Palabra | Antes | Ahora |", "|:---:|:---:|:---:|:---:|"]
E = {"=": "segura", "*": "dudosa", "x": "hueco", "+": "falta"}
o += [f"| {i} | {w} | {E[a]} | {E[b]} |" for i, w, a, b in cambios]
(R/"resultados/cotejo_img62.md").write_text("\n".join(o) + "\n", encoding="utf-8")
