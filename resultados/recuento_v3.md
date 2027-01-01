# Recuento por palabras con las dos copias de la cara (1 de enero de 2027)

La misma regla que en `recuento_v2.md`: palabras enteras; toda letra puesta, cambiada o dudosa quita la palabra de las seguras. La misma lista de 206 palabras. Lo único nuevo son los signos de la cara, que ahora salen del consenso de dos copias (`transcripcion/img62_consenso.txt`; motivos en `cotejo_img62.md`). La vuelta no cambia. Lista completa en `palabras_v3.tsv`; la escribe `analisis/consenso_img62.py`.

| | Palabras | Seguras | Con signo dudoso | Huecos | Seguras, % | Con las dudosas, % |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| 30 de diciembre | 207 | 145 | 18 | 44 | 70,0 | 78,7 |
| Tras la copia a ciegas de la vuelta | 207 | 146 | 16 | 45 | 70,5 | 78,3 |
| Con el descifrado de 1837 | 206 | 154 | 19 | 33 | 74,8 | 84,0 |
| **Con las dos copias de la cara** | **206** | **132** | **39** | **35** | **64,1** | **83,0** |

- **Baja la cuenta: de 154 a 132 palabras seguras.** Veintitrés palabras seguras tienen ahora un signo en el que las copias no coinciden y que la forma no decide (21) o que la forma da a la copia B (2: «non» y «royale»). Una sube: «de» (palabra 81), que la copia A marcaba dudosa y B copia sin duda.
- **Casi todo lo que baja sigue en las dudosas.** Con las dudosas, la cuenta pasa del 84,0 % al 83,0 %. Lo que cambia es cuánto se puede dar por seguro.
- **Los ocho números de palabra** que deben su valor al descifrado de 1837 siguen entre las seguras. Sin ellos, serían 124 (60,2 %).
- **No se ha forzado ninguna palabra.** Las diferencias se decidieron solo por la forma del signo, sin mirar cuántas faltaban para ningún umbral. Quien decidió conocía la lectura: por eso lo que la forma no decide se queda dudoso.
- **Las dos copias las hicieron modelos de Claude**, por separado; la B, sin ver la tabla, la lectura ni la copia A. Una persona que mirase la foto podría resolver parte de las dudosas.

| N.º | Palabra | Antes | Ahora | Signo |
|:---:|:---:|:---:|:---:|:---:|
| 7 | elle | segura | dudosa | E2.5 |
| 15 | avoir | segura | dudosa | 2.1 |
| 17 | bonté | segura | dudosa | 2.4 |
| 25 | Majesté | segura | dudosa | 4.2 |
| 28 | suivante | segura | dudosa | 4.13 |
| 29 | Par | segura | dudosa | 5.5 |
| 38 | frère | segura | dudosa | 8.2, 8.3, 8.4, 8.6 |
| 40 | Sa | segura | dudosa | 8.11 |
| 41 | Majesté | segura | dudosa | 9.1 |
| 48 | son | segura | dudosa | 10.10, 10.12 |
| 52 | bien | segura | dudosa | 10.18, 11.1 |
| 55 | le | segura | dudosa | 11.11 |
| 57 | qu | segura | dudosa | 12.3 |
| 59 | lui | segura | dudosa | 12.8 |
| 60 | donne | segura | dudosa | 12.13 |
| 62 | nouveau | segura | dudosa | 12.18 |
| 67 | démarches | segura | dudosa | 13.18, 14.6 |
| 72 | oncle | segura | dudosa | 15.11, 15.12, 15.13 |
| 80 | plan | segura | dudosa | 16.17 |
| 81 | de | dudosa | segura | 16.20 |
| 84 | non | segura | hueco | 17.14: B copia 133, que la tabla no tiene |
| 93 | royale | segura | hueco | 20.5: B copia y (= t) donde A copia q (= l); 20.3, dudoso |
| 113 | manière | segura | dudosa | 23.11 |
| 123 | voix | segura | dudosa | 25.17 |
