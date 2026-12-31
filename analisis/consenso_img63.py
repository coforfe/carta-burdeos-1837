"""Monta el consenso de la vuelta (imagen 63) a partir de la copia A y de las decisiones tomadas al volver a la imagen.
No cambia ninguna de las dos copias. Uso: python3 -I analisis/consenso_img63.py ."""
import sys, pathlib
R = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
A = {}
for l in (R/"transcripcion/img63.txt").read_text(encoding="utf-8").splitlines():
    if l and l[0] != "#": n, t = l.split(" | "); A[int(n)] = t.split()
# (renglón, puesto en A, en A, en B, decisión, tipo, motivo). tipo R = regla (una copia segura y la otra dudosa con lo mismo); F = decidido por la forma; D = sigue dudoso
D = [
 (1,2,"218","218?219","218","R",""), (3,22,"R?","z","r?","F","pie ancho y abierto; no es la z angulosa de esta hoja"),
 (5,3,"i_","i","i_?","D","el sitio de la raya queda bajo tinta de la cara"), (5,7,"w","w?u","w","R",""), (5,15,"q","q?9","q","F","rabo recto, sin el gancho de los 9; B ve otro signo delante: es tinta de la cara"),
 (5,16,"z?","z?","z?","D","las dos copias dan z, las dos con duda"),
 (6,1,"k","k?","k","R",""), (6,3,"u?","u","u","R",""), (6,12,"104?","k?","104?","D","se ve el 1; el final está cortado por la otra cara"),
 (6,14,"q","q?9","q","F","rabo recto"), (6,16,"120?","12?","12?","D","1 y 2 claros; la tercera cifra no se ve"), (6,18,"f?","f?","f","F","el trazo largo con lazo es entero; lo que lo cruza es de la cara"),
 (7,11,"k?","k","k","R",""), (7,14,"111?","211?217","111?211","D","el primer signo tiene base de 2 o cruce de la cara"), (7,15,"y","y?9","y","R",""),
 (7,17,"[?]","y?","[?]","D","solo restos"), (7,19,"x","x?","x","R",""), (7,20,"[?]","h?k","[?]","D","trazo largo y óvalo: podría ser un 6"),
 (8,4,"g","y?9","g","F","rabo doble, cerrado en lazo"), (8,5,"q","q?9","q","F","rabo recto"), (8,6,"k","[?]","k?","D","muy cruzado"), (8,7,"i","i?","i","R",""),
 (8,8,"k","75","75?k","D","tiene la barra alta del 5"), (8,9,"y","q?9","y?q","D","cabeza tapada"), (8,10,"2","z","z","F","bajo y anguloso; nota de A y copia B coinciden"),
 (8,13,"114?","112?114","114?112","D",""), (8,15,"113","113?112","113","R",""), (8,17,"91?","91","91","R",""), (8,20,"x?","x?s","x?","D",""), (8,21,"d?","[?]","d?","D",""), (8,22,"k","[?]","k?","D",""),
 (9,3,"q","q?9","q","F","rabo recto"), (9,6,"z?","s?x","z?","D",""), (9,8,"88?","85?82","88?","D","la segunda cifra tiene rabo hacia arriba, como otros 8"), (9,12,"[?]","[?]","[?]","D","las dos copias ven algo; casi todo es tinta de la cara"),
 (9,13,"q","7?y","q?","D","solo el rabo es de esta cara"), (9,14,"t","t?","t","R",""), (9,15,"w","x?","w?","D",""), (9,17,"79","89","79?","D",""), (9,20,"86","84?87","86?","D",""),
 (10,2,"i_","i","i_?","D","no se ve raya, pero su sitio lo tapa la cara"), (10,3,"y","q?9","y","F","cabeza abierta, dos puntas"), (10,6,"1","1?7","1","R",""),
 (10,15,"[?]","6?","[?]","D","triángulo con trazo largo hacia arriba"), (10,16,"i","i_","i_","F","la raya de debajo se ve"), (10,17,"s?","s","s","R",""), (10,19,"z","x","z","F","punta arriba y base recta; lo que la cruza es de la cara"),
 (11,11,"94","94?92","94","R",""), (11,12,"117?","117","117","R",""), (11,15,"i_","[tachado]","[?]","F","borrón y un signo como 9 o q; la i con raya que se veía es de la cara"), (11,20,"88","87?88","88?","D",""),
 (12,1,"53","53?55","53","R",""), (12,2,"4?","h?","4?","D","4 y h se escriben igual"), (12,6,"81","81?87","81","R",""), (12,8,"[?]","94?92","[?]","D","se ve un 9; la segunda cifra no"), (12,22,"x","a?x","x","R",""),
 (13,1,"75","75?72","75","R",""), (13,3,"104?","104","104","R",""), (13,9,"[?]","79?","79?","F","un 7 y un 9 de rabo largo, repasados"), (13,11,"q","q?9","q","F","rabo recto"), (13,12,"1","[?] 1?h","1","F","un solo trazo; lo demás es de la cara"), (13,13,"88","82","88?","D",""),
 (14,2,"[?]","f z?2","z?","F","la f es el rabo de la del renglón 13; queda un signo como z"), (14,3,"s","s?","s","R",""), (14,5,"[?]","y?","y?","D",""), (14,7,"2","z","2?z","D",""), (14,10,"i","i?","i","R",""), (14,15,"91?","94?91","91","F","un solo trazo tras el 9"),
 (15,8,"92","92?98","92","R",""), (15,9,"4?","h?","4?","D","4 y h se escriben igual"), (15,11,"2?","x?","[?]","D",""), (15,13,"4?","h?","4","F","forma clara de 4 o h"), (15,15,"1","h?k","1","F","un solo trazo"), (15,18,"106","166?","106","F","la cifra de en medio es un óvalo cerrado, sin el trazo alto del 6"),
 (16,1,"113?","112?113","113?","D",""), (16,7,"91?","91?97","91","F","la barra alta es de la cara"), (16,9,"113","113?112","113","R",""), (16,16,"k","75?15","k","F","el rasgo largo sale de abajo, no de arriba como en el 5"),
 (17,1,"89","89?","89","R",""), (17,7,"k","k?10","k","R",""), (18,4,"90","90?92","90","R",""), (18,13,"87","87?81","87","R",""),
 (19,3,"s","s?","s","R",""), (19,6,"R?","w","m?","D","se parece a las m de la cara (renglones 21 y 22), pero lo cruza la otra tinta"), (19,18,"100","1004?104","100","F","dos ceros; el 4 va detrás"),
]
C = {n: list(v) for n, v in A.items()}
for n, p, a, b, d, t, m in D:
    if A[n][p-1] != a: sys.exit(f"no cuadra {n}.{p}: {a} / {A[n][p-1]}")
    C[n][p-1] = d
cab = "# Imagen 63, vuelta. CONSENSO de las copias A (img63.txt) y B (img63_B.txt, a ciegas), 2026-12-31. Lo escribe analisis/consenso_img63.py.\n# ? = sigue dudoso; a?b = duda entre a y b; [?] = no se distingue. Motivos, en resultados/cotejo_img63.md.\n"
(R/"transcripcion/img63_consenso.txt").write_text(cab+"".join(f"{n} | {' '.join(C[n])}\n" for n in sorted(C)), encoding="utf-8")
T = {"R": "regla", "F": "forma", "D": "sigue dudoso"}
k = {t: sum(x[5] == t for x in D) for t in T}
o = ["# Vuelta (imagen 63): cotejo de las dos copias, 31 de diciembre de 2026", "",
 "Copia A: `transcripcion/img63.txt`, hecha conociendo la tabla. Copia B: `transcripcion/img63_B.txt`, hecha a ciegas por un subagente que no vio la tabla, la lectura, el idioma ni la copia A. Ninguna se corrige. Coinciden en 334 de 388 signos alineados (86,1 %).", "",
 "Las dos se cotejaron con la tinta de la cara separada en pantalla. **Quien decidió los desacuerdos conocía la lectura**; por eso, lo que no se decide por la forma sigue dudoso, aunque la frase pida otra cosa.", "",
 f"De {len(D)} signos revisados: {k['R']} por la regla (una copia segura y la otra dudosa con lo mismo), {k['F']} por la forma y {k['D']} siguen dudosos.", "",
 "| Signo | Copia A | Copia B | Queda | Cómo | Motivo |", "|:---:|:---:|:---:|:---:|:---:|:---|"]
o += [f"| {n}.{p} | {a} | {b} | {d} | {T[t]} | {m} |" for n, p, a, b, d, t, m in D]
(R/"resultados/cotejo_img63.md").write_text("\n".join(o)+"\n", encoding="utf-8")
print(len(D), k)
