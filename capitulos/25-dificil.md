---
title: "Problemas difíciles de verdad"
subtitle: ¿Nadie sabe hacerlo deprisa?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Un sudoku terminado se comprueba en un minuto: filas, columnas y bloques. Hacerlo puede costar una tarde.

Con un candado pasa lo mismo. Si te dicen la clave, la pruebas en un segundo. Si no, toca probarlas todas.

## La pregunta

Hay problemas en los que comprobar es fácil, y encontrar, no. **¿Es que no hemos dado con la idea, o es que no la hay?**

## La idea

Nadie lo sabe. Lo que sí se sabe es que se parecen mucho a otros que tienen solución rápida:

| Se hace deprisa | Nadie sabe hacerlo deprisa |
|---|---|
| Pasar una vez por cada **línea** | Pasar una vez por cada **punto** |
| El camino más corto entre dos sitios | El más corto que pasa por todos |
| Repartir en **dos** turnos | Repartir en **tres** turnos |

**Cambia un poco la pregunta, y la idea que tenías ya no sirve.**

## Construcción

### 1 · Una vez por cada punto

En 1857, William Rowan Hamilton inventó [un juego con veinte puntos](https://mathworld.wolfram.com/IcosianGame.html): pisarlos todos, cada uno una vez, y volver al primero.

:::{tip} Predice
En [Dibujar el problema](20-dibujar.md) bastaba con contar las líneas de cada punto. ¿Valdrá también aquí?
:::

```{anywidget} ../widgets/visita.mjs
{"titulo":"La vuelta al mundo","etiqueta":"1 · La vuelta","idea":"Cada punto es una ciudad. Písalas todas una sola vez, y vuelve a la primera.","figuras":[{"nombre":"Veinte ciudades","puntos":{"1":[50.0,5.5],"2":[50.0,18.5],"3":[65.9,29.7],"4":[57.3,41.4],"5":[93.7,37.3],"6":[81.4,41.3],"7":[75.7,59.8],"8":[61.9,55.4],"9":[77.0,88.7],"10":[69.4,78.2],"11":[50.0,78.5],"12":[50.0,64.0],"13":[23.0,88.7],"14":[30.6,78.2],"15":[24.3,59.8],"16":[38.1,55.4],"17":[6.3,37.3],"18":[18.6,41.3],"19":[34.1,29.7],"20":[42.7,41.4]},"lineas":[["1","5"],["1","2"],["2","3"],["3","6"],["3","4"],["4","8"],["5","9"],["5","6"],["6","7"],["7","10"],["7","8"],["8","12"],["9","13"],["9","10"],["10","11"],["11","14"],["11","12"],["12","16"],["13","17"],["13","14"],["14","15"],["15","18"],["15","16"],["16","20"],["17","1"],["17","18"],["18","19"],["19","2"],["19","20"],["20","4"]]},{"nombre":"Once ciudades","puntos":{"1":[93,50],"2":[50,7],"3":[7,50],"4":[50,93],"5":[72,50],"6":[61,31],"7":[39,31],"8":[28,50],"9":[39,69],"10":[61,69],"11":[50,50]},"lineas":[["1","2"],["1","4"],["1","5"],["2","3"],["2","6"],["2","7"],["3","4"],["3","8"],["4","9"],["4","10"],["5","6"],["5","10"],["6","11"],["7","8"],["7","11"],["8","9"],["9","11"],["10","11"]]}]}
```

En el de veinte, el programa encuentra una vuelta pisando 31 puntos. En el de once no hay ninguna, y para saberlo ha pisado **744**.

Para decir que sí, basta con enseñar una vuelta. **Para decir que no, ha habido que probarlo todo.** No se conoce ninguna cuenta rápida que valga para cualquier mapa.

### 2 · Comprobar y encontrar

Diez números. ¿Hay algunos que sumen justo 336?

```{anywidget} ../widgets/taller.mjs
{"titulo":"La suma exacta","etiqueta":"2 · Taller","idea":"Pide 369, que no sale. Después añade un número a la lista y mira cómo se doblan los grupos.","archivo":"datos/25/taller.json","ejemplos":["exacta"]}
```

Comprobar la respuesta es una suma: 79 + 118 + 139. Encontrarla ha costado **990 grupos**. Y cada número de más los dobla:

| Números | Grupos | A diez millones por segundo |
|---|---|---|
| 10 | 1024 | Un instante |
| 30 | 1 073 741 824 | Casi 2 minutos |
| 50 | 1125 billones | Más de 3 años |
| 70 | 1180 trillones | **3,7 millones de años** |

Comprobar, con 70 números, sigue siendo una suma.

### 3 · El mismo problema, disfrazado

Cada punto es un examen. Una línea une dos que comparten algún alumno: no pueden ir en el mismo turno.

```{anywidget} ../widgets/colorea.mjs
{"titulo":"El mismo dibujo","etiqueta":"3 · Los turnos","idea":"Dos puntos unidos no pueden llevar el mismo número. Prueba los tres casos.","casos":[{"nombre":"Dos turnos","turnos":2,"puntos":{"A":[12,14],"B":[48,8],"C":[86,16],"D":[26,48],"E":[62,46],"F":[90,62],"G":[14,84],"H":[52,82]},"lineas":[["A","B"],["A","D"],["A","G"],["B","C"],["C","D"],["C","F"],["D","E"],["D","H"],["E","F"],["F","H"],["G","H"]]},{"nombre":"Tres turnos","turnos":3,"puntos":{"A":[12,14],"B":[47,8],"C":[86,16],"D":[24,46],"E":[54,40],"F":[88,52],"G":[10,82],"H":[46,76],"I":[78,88]},"lineas":[["A","D"],["A","G"],["B","C"],["B","D"],["B","F"],["C","F"],["D","E"],["D","G"],["D","H"],["E","F"],["E","H"],["E","I"],["F","I"],["G","H"],["G","I"],["H","I"]]},{"nombre":"Un sudoku","turnos":4,"puntos":{"1-1":[14,14],"1-2":[38,14],"1-3":[62,14],"1-4":[86,14],"2-1":[14,38],"2-2":[38,38],"2-3":[62,38],"2-4":[86,38],"3-1":[14,62],"3-2":[38,62],"3-3":[62,62],"3-4":[86,62],"4-1":[14,86],"4-2":[38,86],"4-3":[62,86],"4-4":[86,86]},"lineas":[["1-1","1-2"],["1-1","1-3",0.2],["1-1","1-4",0.24],["1-1","2-1"],["1-1","2-2"],["1-1","3-1",0.2],["1-1","4-1",0.24],["1-2","1-3"],["1-2","1-4",0.2],["1-2","2-1"],["1-2","2-2"],["1-2","3-2",0.2],["1-2","4-2",0.24],["1-3","1-4"],["1-3","2-3"],["1-3","2-4"],["1-3","3-3",0.2],["1-3","4-3",0.24],["1-4","2-3"],["1-4","2-4"],["1-4","3-4",0.2],["1-4","4-4",0.24],["2-1","2-2"],["2-1","2-3",0.2],["2-1","2-4",0.24],["2-1","3-1"],["2-1","4-1",0.2],["2-2","2-3"],["2-2","2-4",0.2],["2-2","3-2"],["2-2","4-2",0.2],["2-3","2-4"],["2-3","3-3"],["2-3","4-3",0.2],["2-4","3-4"],["2-4","4-4",0.2],["3-1","3-2"],["3-1","3-3",0.2],["3-1","3-4",0.24],["3-1","4-1"],["3-1","4-2"],["3-2","3-3"],["3-2","3-4",0.2],["3-2","4-1"],["3-2","4-2"],["3-3","3-4"],["3-3","4-3"],["3-3","4-4"],["3-4","4-3"],["3-4","4-4"],["4-1","4-2"],["4-1","4-3",0.2],["4-1","4-4",0.24],["4-2","4-3"],["4-2","4-4",0.2],["4-3","4-4"]],"fijos":{"2-4":3,"3-1":1,"4-2":4,"4-3":2},"texto":"Un sudoku de 4 × 4. Cada casilla está unida a las de su fila, su columna y su bloque. Los cuatro números que vienen puestos no se tocan."}]}
```

Con dos turnos sale solo: pones el primero, y los demás van obligados. Con tres hay que elegir, y a veces volver atrás.

¿Y el sudoku? **Es el mismo problema.** Los puntos son casillas, y los turnos, números. Lo resuelve la misma función, sin cambiarle ni una letra:

```python
def reparte(pisan, turnos, puesto):
    libres = [x for x in pisan if x not in puesto]
    if not libres:
        return puesto
    examen = libres[0]
    ocupados = [puesto[y] for y in pisan[examen] if y in puesto]
    for turno in turnos:
        if turno not in ocupados:
            sale = reparte(pisan, turnos, puesto | {examen: turno})
            if sale:
                return sale
    return None
```

```{anywidget} ../widgets/taller.mjs
{"titulo":"Exámenes y sudokus","etiqueta":"3 · Taller","idea":"Dos programas con la misma función. Solo cambia quién choca con quién.","archivo":"datos/25/taller.json","ejemplos":["turnos","sudoku"]}
```

Pasa con muchísimos más. La vuelta al mundo, la suma exacta y los tres turnos se pueden disfrazar unos de otros. **Si alguien encuentra una manera rápida para uno, la tiene para todos.**

::::{div}
:class: afondo

### Un millón de dólares

Los problemas que se resuelven deprisa forman un grupo que se llama **P**. Los que se comprueban deprisa, otro: **NP**. Si sabes resolver uno, también sabes comprobarlo, así que todo lo que está en P está en NP.

¿Son el mismo grupo? Casi todos los que lo estudian creen que no, y nadie lo ha demostrado. Lo preguntaron en 1971 Stephen Cook y Leonid Levin, cada uno por su lado. [La respuesta vale un millón de dólares](https://www.claymath.org/millennium/p-vs-np/).

Algunos problemas de NP contienen a todos los demás, disfrazados. Se llaman **NP-completos**. Los tres de este capítulo lo son.

«Deprisa» quiere decir aquí que los pasos crecen como n, n², n³… y que no se doblan con cada dato más.

::::

## Conexiones

- [Volver atrás](12-atras.md) y [Podar](13-podar.md) son las armas para estos problemas. No quitan el muro de [Probarlo todo](03-todo.md), pero lo empujan.
- Si no puedes tener lo mejor, puedes tener [casi lo mejor](26-casi.md).

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"ciberseguridad","ruta":"/capitulos/candado","texto":"Cuentas fáciles de hacer y muy difíciles de deshacer: lo difícil, puesto a trabajar."}]}
```

## La grieta

«Es de los difíciles» suena a «ni lo intentes». Mira qué pasa con 200 exámenes y tres turnos:

```{anywidget} ../widgets/pico.mjs
{"titulo":"Lo difícil está en medio","etiqueta":"La grieta","idea":"Más a la derecha, más parejas de exámenes se pisan. Mueve la barra, o inventa un horario nuevo.","archivo":"datos/25/pico.json"}
```

Con 300 parejas que se pisan sobra sitio, y salen a la primera: 200 exámenes, 200 turnos puestos. Con 600, enseguida se ve que no caben. **Lo difícil está en medio**, donde unos salen y otros no: 4975.

Que un problema sea difícil quiere decir que nadie conoce una manera que vaya **siempre** deprisa. No dice que el tuyo sea de los malos. Entre 2005 y 2006 se calculó [el recorrido más corto por 85 900 puntos](https://www.math.uwaterloo.ca/tsp/pla85900/index.html), y es el mejor, seguro.

## Ejercicios

1. **¿Vale?** Alguien dice que 41 + 67 + 94 + 139 son 341. ¿Qué haces para comprobarlo? ¿Y para saber si con los diez números del taller se llega a 369?
2. **Tres a la vez.** Tres exámenes se pisan todos con todos. ¿Bastan dos turnos? Si son cuatro, ¿bastan tres?
3. **Diez más.** Tu programa prueba todos los grupos. Con 30 números tarda un minuto. ¿Y con 40?
4. **Antenas.** Dos antenas cercanas no pueden usar el mismo canal, y hay tres canales. ¿Qué problema es?
5. **¿Cuáles?** Di cuáles se saben hacer deprisa. a) Poner en fila a un millón de personas por altura. b) Repartir unas pesas en dos montones que pesen igual. c) Salir de un laberinto por el camino más corto. d) Recorrerlo por el camino más largo, sin repetir sitio.
6. **El que dice que no.** Un amigo te enseña una vuelta por las veinte ciudades. Otro te jura que en las once no hay ninguna. ¿A cuál puedes comprobar?

::::{div}
:class: afondo

7. **Por qué con once no.** Pinta los once puntos de dos colores, de manera que cada línea una dos distintos. ¿Cuántos hay de cada uno? ¿Por qué no puede haber vuelta?
8. **Solo sí o no.** Una máquina te dice si un horario cabe en tres turnos, pero no cómo. ¿Cómo la usas para sacar el reparto?

::::

## Solucionario

1. Lo primero, una suma: sí, son 341. Para lo segundo hay que probar los 1024 grupos. Y no se puede.
2. No. Cada uno necesita su turno: tres en el primer caso, y cuatro en el segundo.
3. Unas 17 horas. Diez números más son 1024 veces más grupos, y 1024 minutos.
4. El de los tres turnos. Los puntos son antenas, las líneas unen las cercanas, y el turno es el canal.
5. La a y la c. La b es la suma exacta, con la mitad de lo que pesan todas. Y si supieras hacer la d, sabrías si se pueden pisar todos.
6. Al primero: miras que estén las veinte, y que haya línea de cada una a la siguiente. Para creer al segundo tendrías que repetir su trabajo, o encontrar una razón.

::::{div}
:class: afondo

7. Cinco y seis. Al andar cambias de color en cada paso. Para acabar donde empezaste tendría que haber los mismos de uno que de otro.
8. Coge dos exámenes sin unir, únelos y pregunta. Si sigue cabiendo, deja la línea. Si no, es que van juntos: conviértelos en un solo punto. Cuando no queden dos sin unir, cada punto es un turno.

::::
