# Introducción

Este documento presenta el cómputo borrador de materiales del tablero @@BOARD@@: los cables agrupados por especificación, las protecciones y el equipamiento contado por otras disciplinas. Solo cantidades, sin precios.

# Datos de diseño

Se computan @@CIRCUITS@@ circuitos y @@EQUIPMENT@@ renglones de equipamiento, con los datos que entrega el cálculo de cada circuito. Las longitudes de cable se incrementan un @@ALLOWANCE@@ % por desperdicio, @@ROUND_UP@@.

# Metodología general de cálculo

Los cables se agrupan por especificación (material, aislación, conductores de fase y secciones de fase, neutro y protección); su cantidad es:

$$L = \left( \sum_i L_i \right) \left( 1 + \frac{p}{100} \right)$$

Donde:

- $L_i$: longitud de cada circuito de la misma especificación, la que usó su cálculo, en m.
- $p$: incremento por desperdicio declarado por el proyecto, en %.

Se cuenta una protección por circuito, agrupada por tipo, corriente asignada, polos y poder de corte. El equipamiento se toma como lo contó su disciplina. Un dato que falta no se supone: queda como observación del circuito.

# Desarrollo del cálculo

@@TABLE@@

# Resultados

El cómputo tiene @@LINES@@ renglones: @@CABLE_M@@ m de cable y @@DEVICES@@ protecciones.

# Conclusiones

@@OPEN_MATTERS@@

# Referencias

- Método de cómputo portado del motor de compras de la plataforma EPC-291.
- Circuitos y equipamiento entregados por las disciplinas de cálculo.

# Anexos

## Anexo A - Datos de entrada

Los datos de entrada son el tablero, el incremento por desperdicio, el redondeo de longitudes, los circuitos con su cable, su longitud y su protección, y los renglones de equipamiento con su disciplina.
