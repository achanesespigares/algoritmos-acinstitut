---
title: "El último, o el primero"
subtitle: ¿A quién atiendo ahora?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Estás escribiendo. Pones una frase, cambias un título, borras una foto. Te arrepientes y pulsas «Deshacer». ¿Qué se deshace?

Lo último que has hecho. Si pulsas otra vez, lo anterior.

En la panadería es al revés: pasa quien ha llegado antes.

## La pregunta

En los dos sitios hay cosas esperando, y hay que coger una. **¿Por qué punta se coge?**

## La idea

| | Se mete | Se saca |
|---|---|---|
| **Pila** | Encima | La de encima: **la última** que entró |
| **Cola** | Al final | La de delante: **la primera** que entró |

Nadie busca nada, y nadie mira por en medio. Solo se tocan las puntas.

**Por eso cada movimiento cuesta lo mismo, haya diez cosas o un millón.**

## Construcción

### 1 · Deshacer

:::{tip} Predice
Escribes cuatro palabras, deshaces dos y escribes otra. ¿Puedes recuperar las dos que habías deshecho?
:::

```{anywidget} ../widgets/deshacer.mjs
{"titulo":"Deshacer y rehacer","etiqueta":"1 · Dos pilas","idea":"Escribe unas palabras, deshaz, rehaz. Fíjate en qué pila cambia cada vez.","palabras":["Hola","Ana,","nos","vemos","el","lunes"]}
```

Son dos pilas, y lo que sale de una va a la otra. Pero **al escribir algo nuevo, la segunda se vacía**. Por eso a veces «Rehacer» no se deja pulsar.

### 2 · Los paréntesis

En `f(x[2])` todo se cierra bien. En `([)]` también hay uno de cada, y está mal: los dos se cruzan. **Contarlos no basta.**

El que hay que cerrar ahora es el último que se abrió. Eso es una pila:

```python
pareja = {")": "(", "]": "[", "}": "{"}

def bien(texto):
    pila = []
    for letra in texto:
        if letra in "([{":
            pila.append(letra)
        elif letra in ")]}":
            if not pila or pila.pop() != pareja[letra]:
                return False
    return not pila
```

```{anywidget} ../widgets/cierra.mjs
{"titulo":"¿Está bien cerrado?","etiqueta":"2 · Los paréntesis","idea":"Una letra en cada paso. Con «Predicción», di tú si encaja.","archivo":"datos/17/cierra.json"}
```

La idea es de Friedrich Bauer y Klaus Samelson, [en 1955](https://history.computer.org/pioneers/bauer.html): así un ordenador podía leer una fórmula. La llamaban *Keller*, «sótano».

Python también tiene la suya. Cuando una función llama a otra, la última en empezar es la primera en acabar. El `RecursionError` de otros capítulos es eso: una pila que ha crecido demasiado.

### 3 · La cola

:::{tip} Predice
A una ventanilla llega alguien cada minuto, y atender a cada uno son tres. Si atiendes siempre al último que ha llegado, ¿esperarán más, de media?
:::

```{anywidget} ../widgets/turnos.mjs
{"titulo":"La ventanilla","etiqueta":"3 · Los turnos","idea":"Las mismas seis personas, atendidas de dos maneras. Mira quién espera.","nombres":["Ana","Luis","Marta","Pau","Zoe","Iker"],"llegan":[0,1,2,3,4,5],"dura":3}
```

De media esperan lo mismo: 5 minutos. Lo que cambia es el reparto. Con la cola, quien más espera está 10 minutos. Con la pila, **14, y es quien había llegado el segundo**.

Una cola no es más rápida. Es más justa.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Las dos, en Python","etiqueta":"3 · Taller","idea":"Prueba otros textos. En la cola, cambia `popleft` por `pop` y mira quién pasa.","archivo":"datos/17/taller.json","ejemplos":["cierra","cola"]}
```

::::{div}
:class: afondo

### El próximo día con más calor

Tienes los grados de cada día. Para cada uno quieres saber cuánto falta para otro con más calor.

Lo directo es mirar hacia delante desde cada día. Con mil días que van refrescando son 499 500 comparaciones, y todas para nada.

Dale la vuelta: que cada día **espere en una pila** a que le llegue la respuesta.

```{anywidget} ../widgets/calor.mjs
{"titulo":"Los que esperan","etiqueta":"A fondo · El calor","idea":"Cada día se compara solo con el que está encima de la pila. Debajo de cada barra sale cuántos días ha esperado.","archivo":"datos/17/calor.json"}
```

```python
def espera(grados):
    faltan = [0] * len(grados)
    pila = []
    for hoy in range(len(grados)):
        while pila and grados[pila[-1]] < grados[hoy]:
            dia = pila.pop()
            faltan[dia] = hoy - dia
        pila.append(hoy)
    return faltan
```

Doce comparaciones, y mirando hacia delante eran quince. Con aquellos mil días, **999**.

Hay un `while` dentro de un `for`, y aun así es rápido. Ningún día entra dos veces ni sale dos veces: es la razón de la [ventana que se estira](11-dedos.md).

```{anywidget} ../widgets/taller.mjs
{"titulo":"El calor, en Python","etiqueta":"A fondo · Taller","idea":"Pon los grados de tu ciudad. Un 0 quiere decir que no llega ninguno con más calor.","archivo":"datos/17/taller.json","ejemplos":["calor"]}
```

::::

## Conexiones

- En [Volver atrás](12-atras.md) había un `append` al elegir y un `pop` al deshacer. Era una pila.
- La pila y la cola vuelven con los mapas. Con una cola se recorren ola a ola, en el capítulo 21. Con una pila, hasta el fondo, en el 22.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"c","ruta":"/capitulos/pilas","texto":"La pila y la cola por dentro, hechas nodo a nodo."},{"libro":"go","ruta":"/capitulos/canales","texto":"Un canal es una cola: lo primero que entra es lo primero que sale."}]}
```

## La grieta

Para hacer una cola parece que basta con una lista:

```python
siguiente = cola.pop(0)
```

Funciona siempre. Pero al quitar la primera, Python **corre un sitio todas las demás**. Es una línea, y no es un paso: lo avisaba la grieta de [Contar pasos](02-pasos.md).

Vaciar así una cola de 100 000 cosas son **4 999 950 000 mudanzas**. Con `deque` y `popleft`, ninguna.

Con cien cosas no lo vas a notar. Y cuando haya cien mil, nadie sospechará de esa línea.

## Ejercicios

1. **Qué sale.** Metes 1, 2 y 3. Sacas uno, metes el 4 y sacas dos más. ¿Qué ha salido, y en qué orden, si es una pila? ¿Y si es una cola?
2. **¿Pila o cola?** a) La flecha de atrás del navegador. b) Los documentos que esperan a la impresora. c) Las cartas que se van tirando en la mesa, boca arriba.
3. **Dos raros.** ¿Qué contesta el programa con `a)(b`? ¿Y con un texto sin ningún paréntesis?
4. **Del revés.** ¿Cómo le darías la vuelta a una lista con una pila?
5. **Imposible.** En una pila entran 1, 2 y 3, en ese orden, y puedes sacar cuando quieras. ¿En qué orden no pueden salir?
6. **Lo que crece.** Cien paréntesis que abren, y después cien que cierran. ¿Cuántos llega a haber en la pila? ¿Y si son cien parejas `()` seguidas?

::::{div}
:class: afondo

7. **Solo pilas.** ¿Cómo harías una cola con dos pilas? ¿Cuántas veces se mueve cada cosa, como mucho?
8. **El techo.** ¿Por qué el programa del calor no hace nunca más de 2n comparaciones?

::::

## Solucionario

1. Con una pila, 3, 4 y 2. Con una cola, 1, 2 y 3.
2. Pila, cola y pila.
3. `False`: llega un cierre y la pila está vacía. Sin paréntesis, `True`: la pila acaba como empezó.
4. Mételo todo y vuelve a sacarlo.
5. En el orden 3, 1, 2. Si el 3 sale el primero, es que los otros dos siguen dentro, y el 2 está encima del 1. Los otros cinco órdenes sí se pueden.
6. Llega a haber 100. Con las parejas seguidas, nunca más de 1.

::::{div}
:class: afondo

7. Mete siempre en la primera. Para sacar, coge de la segunda, y si está vacía, vuelca antes la primera en ella: al volcarla se da la vuelta. Cada cosa entra y sale de las dos, así que son cuatro movimientos como mucho.
8. Cada comparación acaba de una de dos maneras. O sale un día de la pila, y salen n como mucho. O se para el bucle, y eso pasa una vez por día como mucho.

::::
