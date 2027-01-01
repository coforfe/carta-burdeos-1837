# Los 74 huecos, mirados otra vez en la foto: reglas escritas antes de mirar (2 de enero de 2027)

Encargo: ver si la foto resuelve, sin duda, alguna de las 74 palabras que no son seguras en `palabras_v3.tsv` (39 con signo dudoso, 33 huecos y 2 que faltan). Hoy hay 132 seguras de 206 (64,1 %). Con 155 pasaría del 75 %. **Si no se llega, se dice y se deja.**

## Qué se espera en cada sitio

`huecos_v4_esperado.tsv` (lo escriben `analisis/mapa_huecos_v4.py` y `analisis/esperado_huecos_v4.py`, antes de mirar) da, para cada sitio de esas palabras que está en duda o no da la letra de la lectura, el signo que se espera ver y qué hay que mirar. Son 129 sitios. Para las letras que no da ningún signo copiado, se pregunta si hay un signo que no copió nadie. Para los cambios, el signo esperado es el de la misma letra más parecido al copiado (una cifra de diferencia, o i con raya debajo en vez de i).

## Cómo se mira

- En el visor de PARES (1352752, imágenes 62 y 63), sin descargar nada, con la mayor resolución que dé el visor, en gris y con la tinta de la otra cara separada en color (`borradores/separar_tinta_visor.js`).
- Para cada sitio se escribe primero lo que se ve (número de cifras, raya debajo, lazo cerrado o abierto, cola recta o curva), comparándolo con signos de la misma mano en los que las dos copias coinciden. Después se compara con lo esperado.
- **Un sitio solo se da por resuelto si la forma da el signo esperado y descarta la otra opción.** Si la foto da otro signo, se apunta. Si no decide, sigue dudoso, aunque la frase pida el signo esperado.
- Una palabra pasa a segura solo si se resuelven todos sus sitios. No se cambia la tabla ni la lectura.

## Controles

- **Negativos:** dos sitios en los que la forma ya dio la razón contra la lectura, 17.14 («non»: se ve 133, no 113) y 20.5 («royale»: se ve y, no q). Se miran igual que los demás. Si ahora se «viera» el signo que pide la lectura, la mirada estaría sesgada y no se contaría nada de esta tanda.
- **Positivos:** en cada renglón mirado, un signo vecino en el que coinciden las dos copias debe verse igual.
- Quien mira conoce la lectura y el signo esperado. Por eso la regla es estricta: ante la duda, no cuenta.

## Qué la refutaría

Que los controles negativos cambien, o que un positivo no se vea igual. En ese caso no se cuenta ningún cambio de esta tanda.
