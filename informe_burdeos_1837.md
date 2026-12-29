# Informe: la carta en cifra de Burdeos, 24 de septiembre de 1837

Registro de trabajo. La lectura está en [`lectura_burdeos_1837.md`](lectura_burdeos_1837.md) y el resumen, en [`README.es.md`](README.es.md).

## De qué se partía

- En el mismo expediente hay una carta de Toulouse (imágenes 28 y 29) con letras de la época escritas encima de los números. De ahí salió una primera lista de equivalencias, con dos vueltas del alfabeto.
- La carta de Burdeos no lleva letras encima. Solo se han mirado esas cuatro imágenes, en el visor de PARES.

## Cómo se hizo

1. **Copia de la cara**, por la forma, en `transcripcion/img62.txt`. No se ha corregido nunca.
2. **Tabla.** Con la cara y la carta de Toulouse se vio la regla: tres series de números en orden y un alfabeto corrido cinco puestos. Quedó cerrada en `analisis/tabla_v1.py`.
3. **Trozo apartado.** Antes de abrir la vuelta se escribió qué se esperaba (`resultados/prueba_1_antes_de_mirar.md`) y se guardó la huella de la tabla (`resultados/huella_tabla_v1.txt`).
4. **Tinta de las dos caras.** Se transparentaba. La cara se encajó en espejo sobre la vuelta (231 bloques, error medio de 0,44 píxeles) y se separaron las dos tintas, todo en pantalla.
5. **Copia de la vuelta** en `transcripcion/img63.txt`, y prueba 1.
6. **Repaso de la cara** con la tinta separada, en `transcripcion/img62_revision.txt`. Motivos en `resultados/cambios_img62.md`. Se hizo cuando el texto ya se entendía.
7. **Contexto.** Después de leerla se buscó quién podía ser el «tío». El memorial napolitano que publicó Urquijo Goitia apuntó a don Carlos.

## Pruebas

### Prueba 1 · ¿Funciona en la vuelta la tabla cerrada con la cara? (2026-12-29)

- **Script:** `analisis/prueba_1.py`. **Semilla:** 18370001. **Resultado:** `resultados/prueba_1_resultado.txt`.
- **Antes de mirar:** al menos el 90 % de los signos con valor y al menos el 85 % de las letras iguales a la lectura. La refutaría que la tabla no se separase de las barajadas o que hubiera que cambiar valores.
- **Resultado: pasa.** 368 de 381 signos con valor (96,6 %); 335 de 351 letras iguales a la lectura (95,4 %). Parecido con el francés: −2,540; la mejor de 1.000 tablas barajadas, −3,925; la media, −4,887. No se cambió ningún valor.
- **Límite:** la copia no fue ciega, porque muchos valores ya se reconocían, y la lectura con la que se compara es la nuestra. La huella es local, sin testigo externo.

**Contra letras de la época:** en la carta de Toulouse la tabla coincide en 133 de 142 signos. Las 9 diferencias son todas la «i» sin raya, que allí vale también «i». No es una prueba independiente: la tabla salió en parte de ahí.

## Decisiones

- La tabla cerrada no se toca. 213 «le», 215 «les» y 218 «ses» se añadieron después, solo en la lectura.
- 116 vale «s» y no «q», como daría la regla. Se puso como excepción antes de abrir la vuelta. El 30 de diciembre, al hacer la lectura renglón a renglón, se vio que en «jonction» pide «o» (`resultados/notas_img63.md`).
- La primera idea fue que el tío era Luis Felipe de Francia. Se cambió por don Carlos al ver la genealogía y el memorial. Sigue siendo inferido.
- Las imágenes 68-73 («Clave») parecen de otro sistema y no se han leído.

## Lecturas anteriores

No hemos encontrado ninguna: varias búsquedas en internet y tres en los avisos de Cyphersolver, el 29 de diciembre de 2026. La búsqueda no cubre libros ni tesis.
