---
title: "Un corrector ortográfico"
subtitle: ¿Qué querías escribir?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Escribes «cabalo», y sale una raya roja. Tocas encima, y te propone «caballo».

No entiende lo que escribes. Ni siquiera sabe qué es un caballo. **Cuenta.**

## La pregunta

Hay miles de palabras. **¿Cómo se encuentra la que querías poner, sin mirarlas todas?**

## La idea

Son tres preguntas, y ya sabes contestarlas:

| Pregunta | Con qué se contesta |
|---|---|
| ¿Existe? | Con [cajones](18-cajones.md): se calcula dónde estaría, y se mira ahí |
| ¿Cuáles se le parecen? | Con los [cambios](16-tabla.md) que hay de una palabra a otra |
| ¿Cuál será? | La que más se usa |

Un proyecto casi nunca necesita una idea nueva. **Necesita juntar tres que ya tenías.**

## Construcción

### 1 · Las palabras

Para corregir hay que haber leído. Este corrector ha leído un libro, el *Quijote*: 383 637 palabras, y 22 944 distintas.

De cada una guarda cuántas veces sale. «que», 20 769. «caballo», 198. Y casi la mitad, 11 152, **una sola vez**.

### 2 · Las que están a un cambio

Un cambio es meter una letra, quitarla o poner otra. Aquí contamos también poner dos vecinas al revés, que con el teclado pasa mucho.

Con la [tabla](16-tabla.md) puedes medir «cabalo» contra las 22 944. Son 1 418 599 casillas.

:::{tip} Predice
¿Se te ocurre cómo no mirar las 22 944?
:::

Dale la vuelta. No busques en el diccionario las que se parecen. **Fabrica todas las que están a un cambio, y pregunta cuáles existen.**

```{anywidget} ../widgets/corrector.mjs
{"titulo":"¿Querías decir…?","etiqueta":"2 · El corrector","idea":"Cada cuadrito es una palabra fabricada. Las que existen salen en color. Escribe tú otra, con una falta.","archivo":"datos/29/palabras.json","prueba":["cabalo","quijoje","bentana","habia","vacca"]}
```

Con «cabalo» fabrica 428. Casi todas son disparates, y da igual: preguntar por cada una es abrir un cajón. **428 preguntas, en vez de 1 418 599 casillas.**

### 3 · El programa

```python
def a_un_cambio(palabra):
    salen = set()
    for i in range(len(palabra) + 1):
        antes, luego = palabra[:i], palabra[i:]
        salen.add(antes + luego[1:])                           # quitar
        salen.add(antes + luego[1:2] + luego[:1] + luego[2:])  # dos al revés
        for letra in letras:
            salen.add(antes + letra + luego)                   # meter
            salen.add(antes + letra + luego[1:])               # cambiar
    salen.discard(palabra)
    return salen

def corrige(palabra):
    if palabra in veces:
        return palabra
    existen = sorted([p for p in a_un_cambio(palabra) if p in veces])
    return max(existen, key=veces.get, default="no sé")
```

El del taller solo ha leído el principio del *Quijote*. Es muy poco, y se nota:

```{anywidget} ../widgets/taller.mjs
{"titulo":"El corrector, en Python","etiqueta":"3 · Taller","idea":"Cambia las palabras del final. Después pega en `texto` algo tuyo, más largo.","archivo":"datos/29/taller.json","ejemplos":["corrector"]}
```

Peter Norvig escribió uno así [durante un vuelo](https://norvig.com/spell-correct.html), en 2007, sin internet.

### 4 · ¿Acierta?

No te fíes de tres ejemplos. Ponle un examen: coge palabras del libro, estropéalas con un despiste al azar, y mira si las arregla.

```{anywidget} ../widgets/corrector.mjs
{"titulo":"Cien erratas","etiqueta":"4 · El examen","idea":"Cada casilla es una errata. Toca las que ha fallado: casi siempre se entiende por qué.","archivo":"datos/29/palabras.json","examen":true}
```

Con diez mil erratas, de cada cien:

| | De cada 100 |
|---|---|
| Acierta, eligiendo la más usada | **86** |
| Acertaría, eligiendo una cualquiera | 74 |
| La buena está entre las tres primeras | 96 |
| No se ve: la errata es otra palabra que existe | 3 |

Por eso conviene enseñar tres, y que elijas tú.

::::{div}
:class: afondo

### Que una tilde cueste menos

Escribe «adios». A un cambio está «adiós», que en el *Quijote* sale una vez. Y también «dios», que sale 531. Gana «dios».

Pero no son despistes iguales. Olvidar una tilde pasa todos los días. Meter una a de más, casi nunca.

```{anywidget} ../widgets/corrector.mjs
{"titulo":"Las tildes, primero","etiqueta":"A fondo · Las tildes","idea":"Prueba cada palabra con el botón y sin él.","archivo":"datos/29/palabras.json","prueba":["adios","dias","oido","medico","ningun"],"tildes":true}
```

Un buen corrector no mira solo **cuánto se usa** una palabra. Mira también **lo fácil que es equivocarse así**.

::::

## Conexiones

- Es el mismo giro que en [Ir directo](18-cajones.md): en vez de buscar la pareja de cada uno, preguntas por la que falta.
- Quedarse con la más usada es ser [goloso](14-goloso.md): acierta casi siempre, y no lo promete.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"mojo","ruta":"/capitulos/quijote","texto":"Contar las palabras del Quijote, cada vez más deprisa."},{"libro":"ia","ruta":"/capitulos/inventar","texto":"Otra máquina que contesta aunque no lo sepa, y por qué."}]}
```

## La grieta

Escribe «foto».

```{anywidget} ../widgets/corrector.mjs
{"titulo":"Un corrector de 1615","etiqueta":"La grieta","idea":"Todas están bien escritas. Mira qué propone.","archivo":"datos/29/palabras.json","prueba":["foto","tren","ordenador","tomate","patata","móvil"],"mete":true}
```

Propone «voto». Para «tren», «tres». Para «ordenador», «ordenado».

El programa es el de antes, y funciona. Lo que pasa es que **solo sabe lo que ha leído**, y lo que ha leído acaba en 1615. Para él, «tren» es una errata.

Y al revés: «ay que ir» le parece perfecto. Las tres palabras existen, y las mira de una en una.

Lo primero no se arregla programando mejor, sino **dándole otra cosa que leer**. Lo segundo pide mirar las palabras de al lado. Ahí empieza otro libro.

## Ejercicios

1. **A mano.** ¿Qué palabras salen de «sol» quitando una letra? ¿Y poniendo dos vecinas al revés?
2. **Cuántas se fabrican.** El programa usa 33 letras, contando las que llevan tilde. En una palabra de cinco, ¿cuántas palabras salen metiendo una letra?
3. **¿Y si crece?** El diccionario pasa a tener el doble de palabras. ¿Cuántas preguntas hace ahora con «cabalo»? ¿Y las casillas de la tabla?
4. **Dos despistes.** «murcielago» no encuentra nada a un cambio, y eso que en el *Quijote* sale «murciélagos». ¿Cuántos cambios hay?
5. **Un examen fácil.** Las palabras del examen salen del *Quijote*, y el diccionario, también. ¿Por qué es hacer trampa?
6. **Tu apellido.** Sale subrayado, y te propone otra cosa. ¿Qué tiene que hacer el botón «Añadir»?

::::{div}
:class: afondo

7. **A dos cambios.** Con «cabalo» salen 428 a un cambio. ¿Por qué a dos no salen 428 × 428?
8. **¿Adiós o dios?** En un texto sale «adiós» 10 veces y «dios» 500. Una de cada 20 veces alguien olvida la tilde de «adiós». Una de cada 10 000 mete una a delante de «dios». Lees «adios». ¿Cuál apostarías?

::::

## Solucionario

1. Quitando, tres: «ol», «sl» y «so». Al revés, dos: «osl» y «slo». Solo existe «so».
2. Hay seis sitios y 33 letras: 198, y alguna repetida.
3. Las mismas 428: dependen de tu palabra, y no del diccionario. Las casillas, el doble.
4. Dos: falta la tilde y falta la s.
5. Porque nunca le preguntan por una palabra que no conozca. Con un mensaje de hoy acertaría mucho menos.
6. Meterla en el diccionario. Desde ese momento existe, y no hay nada que corregir.

::::{div}
:class: afondo

7. Porque muchas se repiten: cambiar la primera letra y luego la última da lo mismo que al revés. Salen 84 398, y 428 × 428 son 183 184.
8. «adiós». De 10 salen 0,5 erratas así, y de 500 salen 0,05. Es diez veces más probable, aunque «dios» se use cincuenta veces más.

::::
