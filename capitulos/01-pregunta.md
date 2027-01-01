---
title: "Qué me están pidiendo"
subtitle: ¿Y si contesto a otra pregunta?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Final de curso. Hay un diploma para **quien más ha mejorado**, y tienes las notas de cuatro alumnos en la mesa.

Cuatro profesores miran las mismas notas. Cada uno hace bien sus cuentas. Y cada uno da el diploma a un alumno distinto.

## La pregunta

Nadie se ha equivocado al sumar. **¿Qué ha pasado?**

## La idea

Han contestado a cuatro preguntas distintas. «Mejorar» parece una palabra clara, y no lo es.

Antes de pensar *cómo* se resuelve un problema, hay que poder decir tres cosas:

| Qué hay que decir | En el diploma |
|---|---|
| **Qué me dan** | Cuatro notas de cada alumno, en orden |
| **Qué tengo que devolver** | Un nombre |
| **Qué hace que una respuesta sea mejor que otra** | Aquí está el lío |

La tercera es la que se olvida. **Un problema está entendido cuando dos personas lo resuelven a mano y les sale lo mismo.**

## Construcción

### 1 · Cuatro ganadores

:::{tip} Predice
Mira las cuatro tarjetas, sin tocar nada. ¿A quién le darías tú el diploma?
:::

```{anywidget} ../widgets/mejora.mjs
{"titulo":"¿Quién ha mejorado más?","etiqueta":"1 · El diploma","idea":"Elige qué significa «mejorar» y mira quién gana.","archivo":"datos/01/mejora.json"}
```

Cuatro maneras de entenderlo, y cuatro ganadores. Ninguna está mal. Lo que está mal es no haber elegido.

### 2 · Escribir la frase otra vez

Una frase está lista cuando ya no se puede discutir:

| Lo que se dijo | Lo que hay que decir |
|---|---|
| Quien más ha mejorado | Quien tenga la mayor diferencia entre su última nota y la primera |
| El más rápido | Quien tarde menos en el total, sin contar los descansos |
| Los mejores de la clase | Los tres con la media más alta. Si hay empate en el tercero, entran todos |

Fíjate en lo que tienen en común las de la derecha: **se pueden calcular**. Ya casi son un programa.

```{anywidget} ../widgets/taller.mjs
{"titulo":"El diploma, en Python","etiqueta":"2 · Taller","idea":"Toda la decisión está en una línea: el `return`. Cámbialo por `return n[-1] / n[0]` y mira quién gana.","archivo":"datos/01/taller.json","ejemplos":["mejora"]}
```

### 3 · Los casos raros deciden por ti

Ya tienes la frase. Ahora hazle preguntas difíciles:

:::{tip} Predice
Mides la mejora dividiendo la última nota entre la primera. Llega un alumno que empezó con un **0**. ¿Qué pasa?
:::

No se puede dividir entre 0, y el programa se para. Pruébalo en el taller: con esa regla puesta, cambia el 5 de Ana por un 0.

Tres casos que conviene mirar siempre:

- **El más pequeño.** Un alumno con una sola nota. ¿Ha mejorado 0, o no participa?
- **El empate.** Dos con la misma mejora. ¿Gana el primero de la lista? ¿Los dos?
- **El extremo.** Todos han empeorado. ¿Hay diploma?

Ninguno es un detalle. **Si no lo decides tú, lo decide el programa**, y no te avisa. Con un empate, el de arriba se queda con el primero que encuentra.

### 4 · Lo que sobra

Los problemas de los libros traen los datos justos. Los de verdad traen de más, y a veces de menos.

```{anywidget} ../widgets/sobra.mjs
{"titulo":"La misma academia, cuatro preguntas","etiqueta":"4 · Los datos","idea":"Marca solo los datos que hacen falta para contestar.","datos":{"abre":"Abre a las 9:00","aulas":"Tiene 3 aulas","alumnos":"Hay 42 alumnos","tope":"Caben 8 en cada aula","dura":"Cada clase dura 90 minutos","paga":"Cada alumno paga 12 €"},"preguntas":[{"texto":"¿Cuántos grupos hacen falta, como poco?","usa":["alumnos","tope"],"respuesta":"Cinco grupos de 8 son 40, y quedan 2 sin sitio. Hacen falta **6 grupos**."},{"texto":"¿En cuántos turnos caben todos, llenando las aulas?","usa":["aulas","alumnos","tope"],"respuesta":"Son 6 grupos y hay 3 aulas: **2 turnos**."},{"texto":"¿A qué hora acaba el último turno, si van seguidos?","usa":["abre","aulas","alumnos","tope","dura"],"respuesta":"Dos turnos de hora y media son 3 horas: acaba a las **12:00**. Aquí solo sobra el precio."},{"texto":"¿Cuánto se cobra si vienen todos una vez?","usa":["alumnos","paga"],"respuesta":"42 · 12 = **504 €**. Las aulas no pintan nada."}]}
```

La academia no cambia. Cambia la pregunta, y con ella **los datos que importan**.

### 5 · El mismo problema, con otra ropa

Ahora al revés: historias que no se parecen en nada y son el mismo problema.

```{anywidget} ../widgets/disfraz.mjs
{"titulo":"Seis historias, tres problemas","etiqueta":"5 · Disfraces","idea":"Di a cuál de los tres problemas pertenece cada historia.","problemas":{"aula":"Que no se pisen","monedas":"Cantidad justa, pocas piezas","cajas":"Dos montones iguales"},"historias":[{"texto":"Un dentista tiene una sola silla. Le piden muchas citas, cada una con su hora de empezar y de acabar. ¿A cuántas personas puede atender?","es":"aula","clave":"Se eligen citas, y lo impide que dos coincidan en el tiempo."},{"texto":"Hay que cubrir una estantería de 6 metros justos con tablones de 1, 3 y 4 metros, usando los menos posibles.","es":"monedas","clave":"El largo es la cantidad, y los tablones son las monedas."},{"texto":"Cinco maletas y dos coches. Que los dos lleven un peso parecido.","es":"cajas","clave":"Se reparte entre dos, y se mira la diferencia."},{"texto":"Un telescopio y veinte equipos. Cada uno quiere mirar su estrella a una hora concreta, y solo puede mirar uno a la vez.","es":"aula","clave":"El telescopio es la silla del dentista. Las observaciones son las citas."},{"texto":"Patio de recreo. Cada niño tiene unos puntos según lo bien que juega, y hay que hacer dos equipos igualados.","es":"cajas","clave":"Los puntos son los kilos. Los equipos son los coches."},{"texto":"Franquear una carta con 1,40 € exactos, pegando pocos sellos de los que hay en el cajón.","es":"monedas","clave":"El franqueo es la cantidad, y los sellos son las monedas."}]}
```

Por eso merece la pena quitarle la ropa a un problema. **Si ya sabes resolver el del aula, sabes resolver el del telescopio.**

Los tres salen en el libro: las cajas, en el [capítulo 3](03-todo.md). Las monedas y el aula, en el [14](14-goloso.md).

## Conexiones

- En el capítulo 2 se cuenta lo que cuesta una idea. Solo tiene sentido si la idea contesta a la pregunta.
- En el capítulo 3 se prueban todas las respuestas posibles y se queda la mejor. Para eso hay que saber **qué es ser mejor**.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"python","ruta":"/capitulos/especificacion","texto":"Entrada, salida y ejemplos, escritos antes que el programa."},{"libro":"programar","ruta":"/capitulos/decir","texto":"La misma frase confusa, cuando se la dices a una IA."},{"libro":"sql","ruta":"/capitulos/proyecto-academia","texto":"Una academia de verdad, con todos sus datos en tablas."}]}
```

## La grieta

Los cuatro programas del diploma **están bien**. No dan ningún error, y cada uno pasa sus pruebas.

Si eliges el que no era, el ordenador te dará un nombre igual de seguro. Y no hay manera de notarlo mirando el programa, porque el fallo no está ahí: está entre la frase y el programa.

Solo lo puede ver quien hizo el encargo. Por eso, antes de programar, **enséñale tres casos resueltos a mano** y pregúntale si es eso lo que quería.

## Ejercicios

1. **Ordena la clase.** «Ordena los alumnos por nota». Di tres cosas que esa frase no dice.
2. **La racha.** Apuntas un 1 los días que llueve y un 0 los que no: 1, 1, 0, 1, 1, 1, 0, 1. ¿Cuánto dura la racha de lluvia más larga? ¿Qué devuelves si no ha llovido ningún día?
3. **El máximo menos el mínimo.** Alguien propone medir la mejora restando la nota más baja de la más alta. ¿Quién gana? Un alumno saca 9, 7, 5 y 3. ¿Qué dice esa regla de él?
4. **Falta un dato.** En la academia del apartado 4, ¿cuántos profesores hacen falta para el primer turno? ¿Y para saber cuánto gana la academia en una clase?
5. **Otro disfraz.** Un cine tiene una sala y veinte películas, cada una con su horario fijo. Quiere poner las máximas posibles. ¿Qué problema es?
6. **Otra regla.** En el taller, mide la mejora como la última nota menos la media de las tres anteriores. ¿Quién gana?

::::{div}
:class: afondo

7. **Comprar y vender.** Otra regla: la mayor subida entre dos exámenes cualesquiera, aunque no sean seguidos, siempre que el segundo sea posterior. ¿Quién gana? ¿Por qué es el mismo problema que elegir qué día comprar algo y qué día venderlo para ganar lo máximo?
8. **Nunca sube.** Con la regla del 7, un alumno saca 9, 7, 5 y 3. ¿Cuál es su mayor subida? Hay dos respuestas razonables. Di qué se decide con cada una.
::::

## Solucionario

1. Si va de mayor a menor o al revés. Qué nota se usa, si hay varias: la última, la media… Y qué se hace con los empates. También vale preguntar por los que no tienen nota.
2. Dura 3 días. Si no ha llovido nunca, lo razonable es devolver 0. Lo importante es haberlo decidido: un programa que busca «el principio de la racha» se puede parar ahí.
3. Gana Biel, con 8 − 3 = 5. El que saca 9, 7, 5 y 3 se lleva un 6, y ganaría el diploma **habiendo empeorado en todos los exámenes**. La regla no mira el orden.
4. Tres, uno por aula, suponiendo que cada clase tenga un profesor. Para lo que gana la academia faltan los gastos: lo que cobran los profesores, el alquiler… Con los datos que hay no se puede saber.
5. El del aula: que no se pisen. La sala es el aula, y las películas son las clases.
6. Gana Ana: `return n[-1] - sum(n[:-1]) / 3` le da 8,5 − 6 = 2,5.

::::{div}
:class: afondo

7. Gana Biel, con 5: del 3 al 8. Las notas son los precios de cada día. El primer examen es el día en que compras, y el segundo, el día en que vendes. Por eso el segundo tiene que ser posterior: no puedes vender antes de comprar.
8. Una es −2, la menos mala de las subidas. La otra es 0, «no elegir nada». Con la primera obligas a comprar y a vender aunque se pierda. Con la segunda dejas quedarse en casa.
::::
