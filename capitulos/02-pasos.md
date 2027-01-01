---
title: "Contar pasos"
subtitle: ¿Qué pasa con mil veces más datos?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

En una fiesta hay cinco personas. Para que todas se saluden hacen falta 10 apretones de manos.

Llegan otras cinco. Ahora hay el doble de gente. ¿El doble de apretones? No: hacen falta **45**.

## La pregunta

Tu programa va bien con cien datos. **¿Qué pasará el día que le lleguen cien mil?**

## La idea

Medir segundos no ayuda: dependen del ordenador, y mañana te compras otro. Así que contamos **pasos**.

| En la fiesta | En un programa |
|---|---|
| Un apretón de manos | Un **paso**: una línea que se ejecuta |
| Cuánta gente hay | El **tamaño**: cuántos datos llegan |
| Que se dé la mano todo el mundo | El **peor caso**: cuando hay que llegar hasta el final |

Y de los pasos no nos importa el número exacto. Nos importa una sola cosa: **si doblo los datos, ¿qué les pasa a los pasos?**

## Construcción

### 1 · El triángulo y la fila

El problema: en una lista de números de socio, ¿hay alguno repetido?

Una manera es comparar cada uno con todos los anteriores:

```python
def repetido(numeros):
    for i in range(len(numeros)):
        for j in range(i):
            if numeros[i] == numeros[j]:
                return True
    return False
```

Otra es mirar cada uno una sola vez y apuntar los que ya has visto:

```python
def repetido(numeros):
    vistos = set()
    for x in numeros:
        if x in vistos:
            return True
        vistos.add(x)
    return False
```

:::{tip} Predice
Pasas de 10 números a 20. ¿Por cuánto se multiplica el trabajo de la primera? ¿Y el de la segunda?
:::

```{anywidget} ../widgets/parejas.mjs
{"titulo":"El triángulo y la fila","etiqueta":"1 · El dibujo","idea":"Cada casilla es una vez que se mira o se compara. Empieza por 5 y ve doblando.","cuantos":[5,10,20,40]}
```

La fila se hace el doble de larga. El triángulo crece **a lo largo y a lo alto**, y por eso se multiplica casi por cuatro.

### 2 · Las líneas, contadas

Ejecutamos los dos programas con números que no se repiten. Es el peor caso: hay que llegar al final.

| Números | Todas las parejas | Apuntar lo visto |
|---|---|---|
| 2 | 8 pasos | 9 pasos |
| 100 | 10 102 pasos | 303 pasos |
| 1000 | 1 001 002 pasos | 3003 pasos |
| 1 000 000 | **1 000 001 000 002 pasos** | 3 000 003 pasos |

Con dos números gana el primero, por un paso. Con un millón, a diez millones de pasos por segundo, uno tarda **más de un día**, y el otro no llega a medio segundo.

**Con pocos datos da igual. Por eso los programas lentos llegan tan lejos sin que nadie los vea.**

```{anywidget} ../widgets/taller.mjs
{"titulo":"Cuéntalo tú","etiqueta":"2 · Taller","idea":"Cambia el 100 por 200 y por 400, y apunta los pasos. ¿Por cuánto se multiplican?","archivo":"datos/02/taller.json","ejemplos":["parejas","apuntar","mitades"]}
```

Con 100 números, la tabla dice 10 102 y el taller dice 10 104. La tabla cuenta solo lo de dentro de la función. El taller, el programa entero.

### 3 · Dobla y mira

Esta es la prueba que conviene hacerle a cualquier programa.

:::{tip} Predice
Buscar en una lista **ordenada** abriéndola por la mitad cuesta 29 pasos con 20 datos. ¿Cuántos con 40?
:::

```{anywidget} ../widgets/crece.mjs
{"titulo":"Dobla los datos","etiqueta":"3 · La prueba","idea":"Cuatro programas, en su peor caso. El tiempo supone diez millones de pasos por segundo.","inicio":10,"programas":[{"cual":"mitades","nombre":"Buscar por mitades en una lista ordenada"},{"cual":"apuntar","nombre":"Mirar cada dato una vez"},{"cual":"parejas","nombre":"Comparar todas las parejas"},{"cual":"grupos","nombre":"Mirar todos los grupos posibles"}]}
```

Son cuatro familias, y casi todo lo que verás en este libro está en una de ellas:

| Si doblas los datos… | Se llama | Hasta dónde llega |
|---|---|---|
| se suman unos pocos pasos | **logarítmico** | Hasta donde quieras |
| los pasos se doblan | **lineal** | Millones de datos |
| los pasos se multiplican por 4 | **cuadrático** | Unos miles |
| los pasos se elevan al cuadrado | **exponencial** | Unas pocas decenas |

El último no es un error. Con 10 cosas hay 1024 grupos. Con 20, más de un millón: **1024 por 1024**.

### 4 · Lo que no importa

Apuntar cuesta 3 pasos por número. ¿Y si alguien lo hace en 5?

Da igual. Sigue doblándose al doblar. Y a partir de unos cuantos datos, sigue ganando a las parejas.

Compara siempre **la familia** primero. Ahorrar una línea solo importa entre programas de la misma.

::::{div}
:class: afondo

### Cómo se escribe

Comparar todas las parejas cuesta exactamente n² + n + 2 pasos. Mira cuánto pone cada trozo:

| n | n² | n + 2 | Lo que pesa n² |
|---|---|---|---|
| 10 | 100 | 12 | el 89 % |
| 100 | 10 000 | 102 | el 99 % |
| 1000 | 1 000 000 | 1002 | el 99,9 % |

Cuando n crece, lo demás desaparece. Así que se dice que cuesta **O(n²)**, y se lee «del orden de n al cuadrado».

Las cuatro familias, así escritas: O(log n), O(n), O(n²) y O(2ⁿ). Lo de dentro dice cómo crece. Los números que multiplican o suman se tiran.
::::

## Conexiones

- [Por mitades](05-mitades.md) cuenta de dónde sale la familia logarítmica. Ordenar cuesta un poco más que mirar cada dato una vez, y bastante menos que comparar todas las parejas: se ve en [Ordenar mezclando](07-mezcla.md).
- «Mirar todos los grupos» es lo que hace el [capítulo 3](03-todo.md). Ya sabes por qué no llega muy lejos.
- Con un conjunto, saber si algo ya está no recorre nada. Cómo puede ser: [Ir directo](18-cajones.md).
- En [Elegir lo mejor cada vez](14-goloso.md), probar todas las maneras de dar el cambio es exponencial. Por eso son 23 pasos contra 26 755 millones.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"c","ruta":"/capitulos/hash","texto":"Cómo consigue un conjunto contestar «¿está?» sin mirar los demás."},{"libro":"sql","ruta":"/capitulos/indices","texto":"Lo mismo en una base de datos: leerla entera, o ir directo."},{"libro":"julia","ruta":"/capitulos/rendimiento","texto":"Cuando ya has contado los pasos y toca mirar el reloj."}]}
```

## La grieta

Coge el segundo programa y cambia el conjunto por una lista: `set()` por `[]`, y `add` por `append`.

Las líneas son las mismas. Los pasos, también: 3003 con mil números. Parece igual de bueno.

No lo es. `x in vistos`, con una lista, **la recorre por dentro**, uno a uno. Con mil números son 499 500 comparaciones que nuestra cuenta no ve. Con el conjunto no hay ninguna.

**Una línea solo es un paso si siempre cuesta lo mismo.** Desconfía de las que esconden un bucle: `in` en una lista, `sorted`, `max`, `sum`…

## Ejercicios

1. **Con cien.** ¿Cuántos pasos da cada programa de la tabla con 100 números? ¿Cuántas veces más da el primero?
2. **Adivina la familia.** Un programa da 200 pasos con 50 datos, 800 con 100 y 3200 con 200. ¿De qué familia es? ¿Cuántos dará con 400?
3. **Uno más.** Otro programa da 7 pasos con 3 datos, 14 con 4, 28 con 5 y 56 con 6. ¿Qué familia es? ¿Por qué no lo llamarías lineal?
4. **Uno detrás de otro.** Un programa recorre la lista entera y, cuando acaba, la vuelve a recorrer. ¿Es cuadrático?
5. **Uno dentro de otro.** Un programa recorre la lista y, con cada dato, hace 10 vueltas de otra cosa. ¿Es cuadrático?
6. **El mejor caso.** La lista es `[5, 5, 1, 2]`. ¿Cuántos pasos da el programa de las parejas? ¿Por qué no se usa ese número para comparar?

::::{div}
:class: afondo

7. **Los apretones.** Explica por qué con n personas hay n·(n − 1)/2 apretones de manos.
8. **La cuenta exacta.** Deduce que comparar todas las parejas cuesta n² + n + 2 pasos. Pista: un `for` de k vueltas se ejecuta k + 1 veces, porque la última ve que ya no quedan.
::::

## Solucionario

1. 10 102 y 303. Unas 33 veces más.
2. Cada vez que se doblan los datos, los pasos se multiplican por 4: es cuadrático. Con 400 dará 12 800.
3. Es exponencial: **un solo dato más** dobla los pasos. En uno lineal, un dato más suma siempre lo mismo.
4. No. Son n pasos y otros n: 2n. Si doblas los datos, se doblan. Es lineal.
5. Tampoco. Son 10 pasos por dato: 10n. El bucle de dentro no crece con la lista. Es lineal.
6. Da 6 pasos, porque encuentra el repetido enseguida. No sirve para comparar: dice lo que pasa con suerte, y tú quieres saber qué pasa el día malo.

::::{div}
:class: afondo

7. Cada persona le da la mano a las otras n − 1. Eso son n·(n − 1). Pero así cada apretón se ha contado dos veces, una por cada mano: se divide entre 2.
8. El `for` de fuera se ejecuta n + 1 veces. El de dentro, en la vuelta i, i + 1 veces: en total, n·(n − 1)/2 + n. El `if`, una vez por pareja: n·(n − 1)/2. Y el `return`, una. Todo junto: (n + 1) + n·(n − 1) + n + 1 = n² + n + 2.
::::
