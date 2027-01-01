# Informe: la carta en cifra de Burdeos, 24 de septiembre de 1837

Registro de trabajo. La lectura está en [`lectura_burdeos_1837.md`](lectura_burdeos_1837.md) y el resumen, en [`README.es.md`](README.es.md).

## De qué se partía

- En el mismo expediente hay una carta de Toulouse (imágenes 28 y 29) con letras de la época escritas encima de los números. De ahí salió una primera lista de equivalencias, con dos vueltas del alfabeto.
- La carta de Burdeos no lleva letras encima. Al principio solo se miraron esas cuatro imágenes, en el visor de PARES.

## Cómo se hizo

1. **Copia de la cara**, por la forma, en `transcripcion/img62.txt`. No se ha corregido nunca.
2. **Tabla.** Con la cara y la carta de Toulouse se vio la regla: tres series de números en orden y un alfabeto corrido cinco puestos. Quedó cerrada en `analisis/tabla_v1.py`.
3. **Trozo apartado.** Antes de abrir la vuelta se escribió qué se esperaba (`resultados/prueba_1_antes_de_mirar.md`) y se guardó la huella de la tabla (`resultados/huella_tabla_v1.txt`).
4. **Tinta de las dos caras.** Se transparentaba. La cara se encajó en espejo sobre la vuelta (231 bloques, error medio de 0,44 píxeles) y se separaron las dos tintas, todo en pantalla.
5. **Copia de la vuelta** en `transcripcion/img63.txt`, y prueba 1.
6. **Repaso de la cara** con la tinta separada, en `transcripcion/img62_revision.txt`. Motivos en `resultados/cambios_img62.md`. Se hizo cuando el texto ya se entendía.
7. **Contexto.** Después de leerla se buscó quién podía ser el «tío». El memorial napolitano que publicó Urquijo Goitia apuntó a don Carlos.

## La mejora del 31 de diciembre de 2026, en orden

1. **Segunda copia de la vuelta, a ciegas** (`transcripcion/img63_B.txt`). La hizo otro modelo, sin ver la tabla, la lectura ni la primera copia.
2. **Cotejo y consenso** (`resultados/cotejo_img63.md`): 334 de 388 signos iguales. Se revisaron 85 y 33 siguen dudosos.
3. **Recuento** (`resultados/recuento_tras_copia_B.md`): de 145 a 146 palabras seguras.
4. **Sobrescrito** (`resultados/sobrescrito_img64.md`): don Manuel de Gaviria, Madrid.
5. **Repaso del expediente en miniatura** (`resultados/expediente_miniaturas.md`), para buscar los números 18, 28, 53 y 183. Ahí apareció el descifrado de la época, en las imágenes 49 y 50, y el borrador de respuesta a «Mr. Muller», en la 48.
6. **Prueba 2 y corrección** de la lectura, ya con ese texto delante.

Los pasos 1 a 4 se cerraron antes de ver el descifrado. El 6, después.

## La mejora del 1 de enero de 2027, en orden

1. **Reglas, antes de la copia** (`resultados/copia_B_cara_reglas.md`): cómo se comparan las dos copias, cómo se decide y cómo se cuenta. Se da el resultado aunque baje.
2. **Segunda copia de la cara, a ciegas** (`transcripcion/img62_B.txt`). La hizo un subagente, en su propia pestaña, sin ver la tabla, la lectura, el idioma ni la primera copia. Se guardó tal como llegó.
3. **Cotejo** (`analisis/cotejo_img62.py`): 407 de 496 signos iguales (82,1 %) si «/» es «f»; 385 de 493 (78,1 %) sin esa equivalencia. La equivalencia se decidió después de ver la primera cifra.
4. **Decisiones en la imagen** (`analisis/consenso_img62.py`, `resultados/cotejo_img62.md`): 32 sitios por la regla; 49 revisados en palabras seguras, 16 decididos por la forma y 33 que siguen dudosos. Consenso en `transcripcion/img62_consenso.txt`.
5. **Recuento** (`resultados/recuento_v3.md`): de 154 a 132 palabras seguras.
6. **Segunda mirada a los 74 huecos** (`resultados/huecos_v4_resultado.md`, 2-1-2027): no cambia ninguna; el máximo posible sin rehacer decisiones ya tomadas era 150.

Durante el paso 4 el visor de PARES mezcló imágenes de otro documento abierto en la misma sesión. Se comprobó el tamaño de cada imagen antes de mirarla (la 62 mide 1001 × 1208).

## Pruebas

### Prueba 1 · ¿Funciona en la vuelta la tabla cerrada con la cara? (2026-12-29)

- **Script:** `analisis/prueba_1.py`. **Semilla:** 18370001. **Resultado:** `resultados/prueba_1_resultado.txt`.
- **Antes de mirar:** al menos el 90 % de los signos con valor y al menos el 85 % de las letras iguales a la lectura. La refutaría que la tabla no se separase de las barajadas o que hubiera que cambiar valores.
- **Resultado: pasa.** 368 de 381 signos con valor (96,6 %); 335 de 351 letras iguales a la lectura (95,4 %). Parecido con el francés: −2,540; la mejor de 1.000 tablas barajadas, −3,925; la media, −4,887. No se cambió ningún valor.
- **Límite:** la copia no fue ciega, porque muchos valores ya se reconocían, y la lectura con la que se compara es la nuestra. La huella es local, sin testigo externo.

**Contra letras de la época:** en la carta de Toulouse la tabla coincide en 133 de 142 signos. Las 9 diferencias son todas la «i» sin raya, que allí vale también «i». No es una prueba independiente: la tabla salió en parte de ahí.

### Prueba 2 · ¿Dice lo mismo la tabla cerrada que el descifrado de 1837? (2026-12-31)

- **Script:** `analisis/prueba_2.py`. **Semilla:** 18370002. **Resultado:** `resultados/prueba_2_resultado.txt`.
- **Antes de mirar** (`resultados/prueba_2_antes_de_mirar.md`): al menos 0,75 de las letras del descifrado, y muy por encima de las tablas barajadas.
- **Resultado: pasa.** La tabla v1 da el 87,3 % de las 884 letras. De 1.000 tablas barajadas, la mejor da el 39,1 % y la media es del 21,3 %.
- **Límite:** cuando se escribió la predicción ya se había leído el descifrado. La medida es limpia porque la tabla, la lectura y las copias eran anteriores, no porque el resultado fuera una sorpresa. Parte de lo que falta son números de palabra que la v1 no conocía y palabras que el descifrado cambia.

## Decisiones

- La tabla cerrada no se toca. 213 «le», 215 «les» y 218 «ses» se añadieron después, solo en la lectura.
- 116 vale «s» y no «q», como daría la regla. Se puso como excepción antes de abrir la vuelta. El 30 de diciembre, al hacer la lectura renglón a renglón, se vio que en «jonction» pide «o» (`resultados/notas_img63.md`).
- La primera idea fue que el tío era Luis Felipe de Francia. Se cambió por don Carlos al ver la genealogía y el memorial. El 31 de diciembre lo confirmó el descifrado de 1837.
- 13 se escribe ahora «la Reine Régente», como en el descifrado de esta carta. En la de Toulouse, la nota de la época pone «Reina Cristina».
- Donde el descifrado de 1837 y los signos no coinciden, se siguen los signos y se anota la diferencia. La excepción es «qui le pousse a»: los signos no hacen frase y se traduce lo que leyeron en 1837.
- «No rechazando» y «elles […] auront» se retiran.
- Las imágenes 68-73 («Clave») parecen de otro sistema y no se han leído.

## Lecturas anteriores

**Sí hay una: el descifrado de 1837**, en las imágenes 49 y 50 del mismo expediente. Se encontró el 31 de diciembre de 2026, después de publicar esta lectura.

Publicada no hemos encontrado ninguna: varias búsquedas en internet y tres en los avisos de Cyphersolver, el 29 de diciembre de 2026. La búsqueda no cubre libros ni tesis.
