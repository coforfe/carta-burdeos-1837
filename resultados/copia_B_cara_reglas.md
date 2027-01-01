# Segunda copia a ciegas de la cara (imagen 62): reglas, escritas antes de tener la copia (1 de enero de 2027)

Pedido por la revisión de Cyphersolver (aviso 5251, punto 1, para la vuelta) y pendiente en `resultados/recuento_v2.md`: «La cara solo tiene una copia. Una segunda, a ciegas, podría mover algunas palabras».

## Las copias
- Copia A = `transcripcion/img62_revision.txt` (la que usan la tabla y la lectura), hecha conociendo la tabla. `img62.txt` es la primera, sin tocar.
- Copia B = `transcripcion/img62_B.txt` (nueva). La hace un subagente nuevo, que no ve la tabla, la lectura, el idioma, la copia A ni esta carpeta. Se guarda en git tal como llega, antes de compararla. Ninguna de las dos se corrige.

## Cómo se decide cada signo
1. Donde A y B coinciden sin duda, el signo queda firme.
2. Donde una duda y la otra da lo mismo sin duda, firme, y se anota («regla»).
3. Donde difieren, se vuelve a la imagen y se decide **por la forma**, con la vista que separa la tinta de la otra cara. Si no se decide, sigue dudoso. Lo que pida la frase no cuenta como motivo: quien decide conoce la lectura.
4. Consenso en `transcripcion/img62_consenso.txt`; motivos, signo por signo, en `resultados/cotejo_img62.md`. `analisis/tabla_v2.py` no se toca.

## Recuento
- La misma lista de 206 palabras y la misma regla de `recuento_v2.md`: palabras enteras; toda letra puesta, cambiada o dudosa hace hueco la palabra. Solo cambian las palabras de la cara.
- Hoy: 154 seguras de 206 (74,8 %). En la cara hay 9 palabras con signo dudoso (*indications, récentes, intention, l, auguste, de, conseil, et, de*) y 14 huecos por letra cambiada.
- Una palabra segura en A puede dejar de serlo si B lee otro signo y la imagen no lo decide. **Se da el resultado aunque baje**, y no se fuerza ninguna palabra para llegar a 155.
- Si A y B coinciden en menos del 80 % de los signos alineados, la copia de la cara es débil: se dice y se discute antes de contar.
