"""Aplica una tabla a una transcripción. Uso: python3 -I analisis/leer.py . transcripcion/img62.txt [tabla_v1]"""
import importlib.util, sys
from pathlib import Path
R = Path(sys.argv[1]); s = importlib.util.spec_from_file_location("t", R/f"analisis/{(sys.argv+['tabla_v1'])[3]}.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
n = c = 0
for l in (R/sys.argv[2]).read_text(encoding="utf8").splitlines():
    if not l or l[0] == "#": continue
    k, b = l.split(" | "); o = ""
    for x in b.split():
        q = x.rstrip("?"); n += 1
        if x == "[?]": o += "¿"; continue
        v = m.T.get(q); c += v is not None
        o += (v if v is not None and len(v) < 2 else f"[{v if v else q}]")+("?" if x != q else "")
    print(f"{k:>3}  {o}")
print(f"{n} signos; con valor en la tabla: {c} ({100*c/n:.1f} %)")
