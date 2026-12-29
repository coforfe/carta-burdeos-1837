"""Tabla v1, cerrada el 2026-12-29 con la cara de la carta de Burdeos (imagen 62) y la carta de Toulouse (imágenes 28-29), antes de abrir la imagen 63.
Regla (inferida, cumplida por todos los signos vistos): alfabeto de 25 letras, sin j (i vale también j).
Series: 75-99, 101-125 y 551-575 en orden; y letras corridas cinco puestos (a=f, b=g, c=h, d=i, e=k ... u=z, v=a, w=b, x=c, y=d, z=e). i_ (i subrayada) = i."""
A = "abcdefghiklmnopqrstuvwxyz"
T = {}
for n in (75, 101, 551):
    for k, a in enumerate(A): T[str(n+k)] = a
for k, a in enumerate(A): T[A[(k+5) % 25]] = a
T["i_"] = "i"; T["R"] = "m"
T.update({"1": "'", "2": ".", "3": ",", "4": "."})                      # puntuación (Toulouse); en Burdeos el 2 hace también de apóstrofo
T.update({"214": "la", "217": "sa", "42": "Naples", "13": "(reine Christine)"})   # Toulouse
T.update({"222": "elle", "P": "la", "N": "l'"})                         # de la cara de Burdeos, por el sentido
T["116"] = "s"                                                          # la regla da q; en la cara vale s las cuatro veces (sous, majesté, est, soit)
NULOS = ["126", "127", "129"]                                           # sin valor en la cara (inferido): siguen a la z = 125
for n in NULOS: T[n] = ""
