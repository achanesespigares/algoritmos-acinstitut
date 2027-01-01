---
title: "Ir directo"
subtitle: ¿Cómo encuentro algo sin buscarlo?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Tienes mil nombres y quieres saber si está «Nora». [Por mitades](05-mitades.md) son diez preguntas, y antes hay que ordenarlos.

Un diccionario de Python la encuentra casi siempre con una o dos. Y no ha ordenado nada.

## La pregunta

Buscar es ir descartando sitios. **¿Y si el propio nombre te dijera dónde está?**

## La idea

| Paso | Con «saco» |
|---|---|
| **1 ·** De la palabra sale un número | s 19 + a 1 + c 3 + o 15 = 38 |
| **2 ·** Del número sale un cajón | La última cifra: el 8 |
| **3 ·** Se abre ese cajón, y ningún otro | Ahí está, o no está |

No buscas: **calculas**. Al guardar y al buscar haces la misma cuenta, y por eso llegas al mismo sitio.

La cuenta se llama *hash*, y los cajones, **tabla hash**.

## Construcción

### 1 · Del nombre al cajón

:::{tip} Predice
Con esa regla, ¿en qué cajón cae «caso»? ¿Y «cosa»?
:::

```{anywidget} ../widgets/cajon.mjs
{"titulo":"Diez cajones","etiqueta":"1 · La cuenta","idea":"Escribe una palabra y mira a qué cajón va. Después cambia la regla. Las tildes no cuentan, y la ñ vale como una n.","palabras":["saco","caso","cosa","asco","ocas"]}
```

Las cinco tienen las mismas letras, y la suma no ve el orden: **todas al mismo cajón**. Multiplicar por 37 antes de sumar cada letra sí lo ve. Salen el 2, el 6, el 8, el 0 y otra vez el 8.

Una buena cuenta es la que reparte.

### 2 · Cuando dos caen juntos

:::{tip} Predice
¿Cuánta gente tiene que haber en una sala para que lo más normal sea que dos cumplan años el mismo día?
:::

```{anywidget} ../widgets/cumple.mjs
{"titulo":"El mismo día","etiqueta":"2 · Los choques","idea":"Cada casilla es un día del año. Repítelo diez veces y apunta con cuántas personas coinciden dos."}
```

Con 23 personas ya pasa más de la mitad de las veces: el 50,7 %. Con 57, el 99 %. Y hay 365 cajones.

**Chocar no es mala suerte: es lo normal.** Así que en cada cajón cabe más de uno. Dentro hay una lista corta, y esa sí se mira entera:

```python
def guarda(clave, valor):
    for pareja in cajones[cajon(clave)]:
        if pareja[0] == clave:
            pareja[1] = valor
            return
    cajones[cajon(clave)].append([clave, valor])

def busca(clave):
    for suya, valor in cajones[cajon(clave)]:
        if suya == clave:
            return valor
    return None
```

### 3 · Que no se llenen

```{anywidget} ../widgets/llena.mjs
{"titulo":"Ocho, o los que hagan falta","etiqueta":"3 · Los cajones","idea":"Sube los nombres con ocho cajones. Después prueba a doblar los cajones cada vez que se llenan.","tallas":[8,32,128,512]}
```

Son nombres inventados, al azar. Con 512 en ocho cajones hay que mirar 33,2 de media. Si los cajones se doblan cuando hace falta, 1,5.

Y esto es lo que se mira **en el peor de los casos**:

| Nombres | En una lista | Por mitades | En cajones |
|---|---|---|---|
| 1000 | 1000 | 10 | **6** |
| 1 000 000 | 1 000 000 | 20 | **8** |

Hay mil veces más nombres, y el cajón más lleno solo pasa de seis a ocho.

Lo propuso Hans Peter Luhn, de IBM, [en un informe interno de 1953](https://spectrum.ieee.org/hans-peter-luhn-and-the-birth-of-the-hashing-algorithm). Los diccionarios y los conjuntos de Python son eso: cajones que se calculan.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Un diccionario, a mano","etiqueta":"3 · Taller","idea":"Añade nombres a la lista. Después deja solo dos cajones, en vez de ocho, y mira cómo quedan.","archivo":"datos/18/taller.json","ejemplos":["cajones"]}
```

### 4 · Para qué sirve

¿Te acuerdas del [vale de 28 €](11-dedos.md)? Dos dedos encontraban la pareja, pero los libros tenían que estar ordenados.

Aquí da igual. Para cada libro, no busques con cuál va. Pregunta **si ya has visto el que le falta**:

```python
def pareja(precios, vale):
    vistos = set()
    for precio in precios:
        if vale - precio in vistos:
            return vale - precio, precio
        vistos.add(precio)
    return None
```

Con mil libros en cualquier orden son mil preguntas. Probar todas las parejas son 499 500.

```{anywidget} ../widgets/taller.mjs
{"titulo":"¿Lo he visto ya?","etiqueta":"4 · Taller","idea":"Cambia el vale, o el orden de los precios. En el otro, cuenta las palabras de una frase tuya.","archivo":"datos/18/taller.json","ejemplos":["pareja","cuenta"]}
```

::::{div}
:class: afondo

### Por qué doblar, y no añadir ocho

Cuando cambia el número de cajones, cambian las cuentas: hay que volver a colocar todos los nombres. ¿No sale caro?

| Cuando se llenan | Mudanzas con mil nombres |
|---|---|
| Añadir ocho cajones | 62 000 |
| Doblar | **1016** |

Doblando, las mudanzas son 8 + 16 + 32 + … + 512. Cada una es tan grande como todas las anteriores juntas, y ocho más. Así que entre todas no llegan al doble de la última.

**Poco más de una por nombre.** Cada mudanza es el doble de cara, pero tarda el doble en volver a hacer falta.

::::

## Conexiones

- En [Contar pasos](02-pasos.md) apuntabas lo visto en un conjunto, y la [libreta](15-memoria.md) era un diccionario. Las dos eran rápidas por esto.
- Los cajones no saben nada del orden. Si preguntas cuál va primero, hay que mirarlos todos. Para eso está el [montón](19-monton.md).

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"c","ruta":"/capitulos/hash","texto":"Los mismos cajones, hechos a mano y con sus listas dentro."},{"libro":"go","ruta":"/capitulos/mapas","texto":"Un mapa no tiene orden, y Go lo desordena a propósito."},{"libro":"ciberseguridad","ruta":"/capitulos/huella","texto":"Otra cuenta con todas las letras: la que avisa si alguien ha tocado un archivo."}]}
```

## La grieta

Guardas la ficha de Ana en su cajón. Un día, alguien corrige el nombre **en la propia ficha**: ahora pone Eva.

```{anywidget} ../widgets/taller.mjs
{"titulo":"La ficha perdida","etiqueta":"La grieta","idea":"Arréglalo: saca la ficha de su cajón antes de cambiar el nombre, y guárdala otra vez después.","archivo":"datos/18/taller.json","ejemplos":["perdida"]}
```

Buscas a Ana. Vas a su cajón, y la ficha que hay pone Eva. Buscas a Eva. Vas a otro cajón, y está vacío. **La ficha está guardada, y no hay manera de encontrarla.**

Por eso Python no te deja usar una lista como clave de un diccionario: da `TypeError`. Una lista puede cambiar, y **lo que decide el cajón no puede cambiar**.

## Ejercicios

1. **A mano.** Sumando las letras, ¿a qué cajón van «sol», «los» y «luna»? La a vale 1, la b vale 2, y la z, 26.
2. **Una regla vaga.** El cajón es la primera letra. ¿Qué pasa con una lista de mil apellidos?
3. **Repetidos.** Tienes mil números y quieres saber si hay dos iguales. ¿Cuántas preguntas haces?
4. **Las mismas letras.** Quieres juntar las palabras que tienen las mismas letras, como «saco» y «cosa». ¿Qué usarías de clave?
5. **Como poco.** Hay 100 nombres en 8 cajones. ¿Cuántos tiene, como poco, el más lleno?
6. **Mal sitio para preguntar.** Con los nombres en un diccionario, ¿cuáles de estas preguntas obligan a mirarlos todos? a) ¿Está Nora? b) ¿Quién va primero por orden alfabético? c) ¿Cuántos empiezan por M?

::::{div}
:class: afondo

7. **Una clase.** Hay 30 alumnos. ¿Qué probabilidad hay de que dos cumplan años el mismo día?
8. **El 31.** Con los diez cajones, alguien multiplica por 31 en vez de por 37. ¿Reparte mejor que la suma?

::::

## Solucionario

1. Al 6, al 6 y al 8. Las sumas son 46, 46 y 48.
2. Hay letras con muchísimos apellidos, como la G: García, González, Gómez, Gutiérrez… Y otras casi vacías. Además, no puedes añadir cajones: no hay más letras.
3. Mil, una por número: «¿te he visto ya?». Probando todas las parejas son 499 500.
4. Las letras ordenadas. «saco», «caso», «cosa», «asco» y «ocas» dan `acos`.
5. Tiene 13. Con 12 en cada uno caben 96, y sobran 4.
6. La b y la c. Con la a vas directo.

::::{div}
:class: afondo

7. El 70,6 %. Es 1 menos la probabilidad de que todos sean distintos: 365/365 · 364/365 · 363/365… y así hasta 336/365.
8. No: reparte exactamente igual. Un número y 31 veces ese número acaban en la misma cifra, así que multiplicar no cambia nada. La cuenta y el número de cajones se eligen a la vez.

::::
