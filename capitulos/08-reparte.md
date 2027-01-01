---
title: "Ordenar repartiendo"
subtitle: ¿Y si dejo que elija el azar?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Hay que poner a una clase en fila, por altura. Señalas a Marc y dices: «los más bajos que Marc, a su izquierda; los más altos, a su derecha».

Con eso, **Marc ya está en su sitio**. No se vuelve a mover. Ahora haces lo mismo con los de la izquierda, y con los de la derecha.

## La pregunta

Si señalas a uno de altura media, cada lado se queda con la mitad. Si señalas al más bajo, casi no has hecho nada. **¿A quién hay que señalar?**

## La idea

Es el capítulo anterior, al revés:

| Mezclar | Repartir |
|---|---|
| Se parte sin mirar | Se parte **por tamaño** |
| El trabajo está al juntar | El trabajo está al partir |
| Siempre salen mitades | Sale lo que salga |

Como los de un lado son todos menores que los del otro, **al final no hay nada que mezclar**: basta con ponerlos seguidos.

## Construcción

### 1 · Señalar

:::{tip} Predice
Son siete. Cada vez que señalas a uno, los de su grupo se comparan con él. ¿Con cuántas comparaciones lo consigues?
:::

```{anywidget} ../widgets/elige.mjs
{"titulo":"Ponlos en fila","etiqueta":"1 · Elegir","idea":"Toca a uno. Los verdes ya están en su sitio.","alturas":[5,2,7,1,6,3,4]}
```

Si aciertas siempre con el de en medio, 10. Si vas señalando a los de los extremos, 21. La misma fila, y **el doble de trabajo**.

### 2 · En Python

Para señalar al de en medio habría que saber quién es. Y si lo supieras, ya los tendrías medio ordenados. Así que lo dejamos a suertes:

```python
def ordena(lista):
    if len(lista) <= 1:
        return lista
    elegido = choice(lista)
    menores = []
    iguales = []
    mayores = []
    for x in lista:
        if x < elegido:
            menores.append(x)
        elif x == elegido:
            iguales.append(x)
        else:
            mayores.append(x)
    return ordena(menores) + iguales + ordena(mayores)
```

Se llama *quicksort*, y al elegido se le suele llamar *pivote*.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Repartir, en Python","etiqueta":"2 · Taller","idea":"Quita la línea de `seed` y ejecútalo varias veces. Los pasos cambian. El resultado, no.","archivo":"datos/08/taller.json","ejemplos":["reparte"]}
```

### 3 · ¿Y por qué no el primero?

Sortear da trabajo. Es más cómodo elegir siempre al primero de la lista. Con una lista revuelta va igual de bien.

:::{tip} Predice
¿Y con una lista que ya estaba ordenada? Pulsa «Ya ordenada» y míralo.
:::

```{anywidget} ../widgets/llamas.mjs
{"titulo":"La superficie es el trabajo","etiqueta":"3 · El dibujo","idea":"Cada tira es un grupo de los que hay que repartir, y debajo van sus dos lados. Lo oscuro es el elegido.","n":60}
```

Un triángulo. Sale a 1770 comparaciones, **todas las parejas que hay**: lo mismo que comparar a cada uno con todos.

Y lo malo es que las listas ya ordenadas no son raras. Son de lo más corriente.

### 4 · Que elija el azar

Eligiendo a suertes también se puede tener mala pata, y dar cada vez con el de la punta. ¿Cuánto preocupa eso?

```{anywidget} ../widgets/azar.mjs
{"titulo":"Diez mil veces","etiqueta":"4 · El azar","idea":"Los mismos cien números, ordenados una y otra vez. Solo cambia el sorteo.","archivo":"datos/08/azar.json"}
```

En diez mil intentos, el peor ha hecho 981 comparaciones. Lo peor posible son 4950.

Hay una diferencia más importante. Si eliges siempre al primero, hay **listas malas**, y te pueden tocar todos los días. Si eliges al azar, no hay listas malas. Solo hay sorteos malos, y son rarísimos. Nadie te puede preparar una lista para fastidiarte, porque ni tú sabes a quién vas a señalar.

::::{div}
:class: afondo

### De dónde sale el 648

De media salen 648 comparaciones, y se puede calcular sin ordenar nada.

Piensa en dos datos. Solo se comparan si **uno de los dos sale elegido antes que todos los que van entre ellos**. Si antes sale uno de en medio, cada uno se va por su lado y no se ven nunca más.

- Dos que van seguidos en el orden final se comparan siempre.
- Con ocho entre medias son diez candidatos: 2 veces de cada 10.
- El primero y el último de cien, 2 veces de cada 100.

Sumando todas las parejas salen **647,85**.
::::

## Conexiones

- Usar el azar para no tener un peor caso fijo es una idea general. Vuelve en [Que decida el azar](27-azar.md).
- El triángulo es el de [Contar pasos](02-pasos.md): comparar todas las parejas.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"r","ruta":"/capitulos/simulacion","texto":"Repetir algo muchas veces para saber qué suele pasar."},{"libro":"python","ruta":"/capitulos/csv-math-random","texto":"`random`: sortear, y repetir el mismo sorteo con una semilla."}]}
```

## La grieta

El programa guarda aparte los `iguales`. Parece un detalle. Quítalo, y manda los que empatan con los mayores.

Ahora ordena 1000 notas, y que todas sean un 7. Cada reparto solo aparta al elegido, y los otros 999 se van al mismo lado. Luego 998. En total, **499 500 comparaciones**. Con la lista de `iguales` son 999: un reparto, y listo.

Y el azar no te salva, porque da igual a quién elijas: son todos iguales.

**El azar te protege de las listas mal colocadas. De las repetidas, no.** Y los datos de verdad están llenos de repetidos: notas, edades, provincias.

## Ejercicios

1. **A mano.** Ordena 4, 7, 1, 9, 3 eligiendo siempre al primero. ¿Cuántas comparaciones haces?
2. **Con quince.** ¿Cuántas comparaciones son, como poco, con 15 personas? ¿Y como mucho?
3. **¿Quién fue?** Después de un reparto, la lista ha quedado así: 2, 1, 3, 5, 9, 7. ¿Quién puede haber sido el elegido?
4. **En el taller.** Ordena `list(range(200))`. Luego cambia `choice(lista)` por `lista[0]` y repite. ¿Cuántos pasos en cada caso?
5. **¿Es estable?** ¿Nuestro programa respeta el orden de los que empatan?
6. **Solo el de en medio.** De 101 personas quieres saber quién es la del medio por altura, y nada más. ¿Hace falta ordenarlas todas?

::::{div}
:class: afondo

7. **Con tres.** ¿Cuántas comparaciones se hacen de media con 3 datos? Haz los casos.
8. **Dos en concreto.** En una lista de 50, ¿qué probabilidad hay de que se comparen el quinto y el noveno del orden final?
::::

## Solucionario

1. Son 6. El 4 se compara con cuatro, y quedan [1, 3] y [7, 9]. En cada pareja, una más.
2. Como poco, 34: 14, luego 6 en cada mitad, y luego 2 en cada cuarto. Como mucho, 105.
3. El 3 o el 5. Son los que tienen todos los menores a la izquierda y todos los mayores a la derecha.
4. Con el azar cambia cada vez, pero ronda los 7200. Con el primero son más de 82 000: once veces más.
5. Sí. Cada lista se llena en el mismo orden en que llegan, y los `iguales` también. Otras versiones, que mueven los datos sin usar listas nuevas, no lo son.
6. No. Se reparte una vez y se mira cuántos quedan a cada lado. La del medio está en uno de los dos, y el otro se olvida.

::::{div}
:class: afondo

7. Dos y dos tercios. Si sale el de en medio, 1 vez de cada 3, son 2. Si sale uno de la punta, son 2 + 1 = 3. La media es (2 + 3 + 3)/3.
8. 2 de cada 5. Son cinco candidatos, del quinto al noveno, y se comparan si el primero en salir es uno de los dos extremos.
::::
