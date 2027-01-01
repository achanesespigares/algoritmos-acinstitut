---
title: "Dos dedos"
subtitle: ¿Hace falta volver a empezar?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Te han dado un vale de 28 € para una librería. Tienes que gastarlo justo, en dos libros. En la estantería están ordenados por precio: 3, 5, 8, 11, 14, 17, 22 y 26.

Coges el más barato y el más caro. Son 29 €. Te pasas.

## La pregunta

Puedes probar las 28 parejas. Pero ese 29 ya te ha dicho algo. **¿Qué parejas puedes descartar sin mirarlas?**

## La idea

| Lo que ves | Lo que ya sabes |
|---|---|
| 3 + 26 se pasa, y el 3 es el más barato | El de 26 se pasa **con cualquiera** |
| 3 + 22 se queda corto, y el 22 es el más caro que queda | El de 3 se queda corto **con cualquiera** |

Un dedo en cada punta. En cada cuenta, uno de los dos libros queda descartado del todo, y su dedo avanza.

**Los dedos no vuelven atrás nunca.** Por eso es rápido.

## Construcción

### 1 · El vale

:::{tip} Predice
Te pasas. ¿Qué dedo hay que mover: el del barato o el del caro?
:::

```{anywidget} ../widgets/dedos.mjs
{"titulo":"Gasta el vale justo","etiqueta":"1 · Dos dedos","idea":"Cada casilla del cuadro es una pareja, con lo que suma. Mueve un dedo y mira qué se tacha.","precios":[3,5,8,11,14,17,22,26],"vales":[28,32]}
```

Seis cuentas, y había 28 parejas. Cada movimiento tacha **una fila o una columna entera**.

Con el vale de 32 no hay ninguna pareja. Y lo sabes con siete cuentas, sin haber probado las demás.

```python
def pareja(precios, vale):
    i = 0
    j = len(precios) - 1
    while i < j:
        suma = precios[i] + precios[j]
        if suma == vale:
            return precios[i], precios[j]
        if suma < vale:
            i = i + 1
        else:
            j = j - 1
    return None
```

| Libros | Todas las parejas | Dos dedos, como mucho |
|---|---|---|
| 8 | 28 | 7 |
| 1000 | 499 500 | 999 |
| 1 000 000 | 499 999 500 000 | 999 999 |

### 2 · La mejor semana

Has apuntado los kilómetros que corres cada día durante cuatro semanas. ¿Cuáles fueron tus mejores siete días seguidos?

Lo natural es sumar siete números, luego otros siete, y así. Pero entre una semana y la siguiente solo cambian **dos días**: el que entra y el que sale.

```{anywidget} ../widgets/ventana.mjs
{"titulo":"Siete días seguidos","etiqueta":"2 · La ventana","idea":"Avanza la ventana de día en día. Con «Predicción», di tú si la suma sube o baja.","km":[5,2,0,7,4,9,3,6,1,8,5,5,0,10,4,3,7,9,2,6,8,1,4,0,6,3,5,2],"dias":7}
```

La mejor semana son 41 km. Y a partir de la segunda, cada una cuesta una suma y una resta.

El ahorro crece con la ventana. Con un año de datos y ventanas de 30 días, son 9744 sumas de una manera y 699 de la otra.

### 3 · Una ventana que se estira

Esta vez no sabes cuánto mide la ventana. Tienes una lista de canciones, en orden, y un viaje de 15 minutos. ¿Cuántas seguidas puedes oír enteras, como mucho?

Los dos dedos salen del principio. El de delante mete canciones. Cuando no caben, el de detrás suelta la primera.

```{anywidget} ../widgets/estira.mjs
{"titulo":"Las canciones del viaje","etiqueta":"3 · Estirar y soltar","idea":"Cada casilla es una canción, con sus minutos. Con «Predicción», di tú si caben.","archivo":"datos/11/racha.json"}
```

Cuatro canciones. En el programa hay un `while` dentro de un `for`, y parece que tenga que ser lento:

```python
def racha(duran, cabe):
    a = 0
    suma = 0
    mejor = 0
    for b in range(len(duran)):
        suma = suma + duran[b]
        while suma > cabe:
            suma = suma - duran[a]
            a = a + 1
        mejor = max(mejor, b - a + 1)
    return mejor
```

No lo es. Cada canción **entra una vez y sale una vez, como mucho**. Con mil canciones son 2000 movimientos, como mucho.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Los tres, en Python","etiqueta":"3 · Taller","idea":"Cambia el vale, los días de la ventana o los minutos del viaje.","archivo":"datos/11/taller.json","ejemplos":["pareja","ventana","racha"]}
```

::::{div}
:class: afondo

### Tres libros

Ahora el vale hay que gastarlo en tres. Con mil libros hay 166 167 000 tríos.

Fija uno, y busca los otros dos con dos dedos entre los que quedan a su derecha. Después fija el siguiente. Son 498 501 cuentas, como mucho.

La idea sirve siempre que puedas decir «si fijo una cosa, lo que queda ya lo sé hacer».
::::

## Conexiones

- [Ordenar mezclando](07-mezcla.md) también usa dos dedos, uno en cada montón. Tampoco vuelven atrás.
- El de detrás no se arrepiente nunca, como el [goloso](14-goloso.md). Aquí se puede, porque lo que suelta ya no le sirve a nadie.
- ¿Y si los precios no están ordenados? También se puede, pero de otra manera: [yendo directo](18-cajones.md).

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"sql","ruta":"/capitulos/ventanas","texto":"Una media móvil: la ventana que se desliza, pedida en una línea."},{"libro":"go","ruta":"/capitulos/slices","texto":"Una ventana a una lista, sin copiar nada."}]}
```

## La grieta

Entre los gastos del mes hay una devolución. Son estos, en orden: 8, 6, −5 y 1. ¿Cuántos seguidos caben en 10 €?

Los cuatro: 8 + 6 − 5 + 1 = 10. Pues `racha([8, 6, -5, 1], 10)` devuelve **3**.

Al meter el 6 se pasa de 10, y suelta el 8. Ya no lo recupera. No sabía que después venía un −5 que lo arreglaba.

Los dos dedos se apoyan en una promesa que no está escrita en el programa. En el vale, que la lista está **ordenada**. En la ventana, que **meter nunca resta**. Si la promesa no se cumple, el programa no avisa: contesta otra cosa.

## Ejercicios

1. **A mano.** La lista es 2, 4, 7, 9, 13 y 16. Busca dos que sumen 22. ¿Cuántas cuentas haces?
2. **Una ventana pequeña.** Con 4, 1, 3, 8, 2 y 6, ¿cuáles son los tres seguidos que más suman?
3. **Los que están en las dos.** Dos listas ordenadas: 2, 5, 8, 11, 14 y 1, 5, 6, 11, 15. Encuentra los números comunes con un dedo en cada lista. ¿Cuándo avanza cada uno?
4. **Del derecho y del revés.** ¿Cuántas comparaciones hacen falta para saber si `reconocer` se lee igual al revés?
5. **Un viaje más corto.** En el taller, ¿cuántas canciones caben en 10 minutos? ¿Y cuántos minutos hacen falta para que quepan seis?
6. **Lo más cerca posible.** Con los libros del principio y un vale de 24 € no hay ninguna pareja justa. ¿Cómo cambiarías el programa para quedarte con la que más se acerque?

::::{div}
:class: afondo

7. **Ni una cuenta de más.** ¿Por qué con n libros nunca se hacen más de n − 1 cuentas?
8. **Tres.** Busca tres libros del principio que sumen 40.
::::

## Solucionario

1. Cinco: 2 + 16, 4 + 16, 7 + 16, 7 + 13 y 9 + 13 = 22.
2. 8, 2 y 6, que suman 16. Las ventanas dan 8, 12, 13 y 16.
3. El 5 y el 11. Avanza el dedo que señala al más pequeño: ese ya no puede estar en la otra lista, porque allí todo lo que queda es mayor. Si son iguales, lo apuntas y avanzan los dos.
4. Bastan 4. Un dedo en cada punta, hacia dentro. La letra de en medio no se compara con nadie.
5. Tres. Y hacen falta 19 minutos.
6. Guarda la mejor hasta ahora, y cámbiala cuando una suma quede más cerca de 24. Los dedos se mueven igual. Sale 25: se queda a 1 €.

::::{div}
:class: afondo

7. Los dedos empiezan a n − 1 puestos de distancia. Cada cuenta que no acierta los acerca un puesto. Cuando se juntan, se acaba.
8. 3, 11 y 26. Fijas el 3, y buscas dos que sumen 37 entre los demás.
::::
