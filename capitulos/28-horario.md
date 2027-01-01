---
title: "El horario de una academia"
subtitle: ¿Cabe todo, y con cuál me quedo?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Septiembre. Cinco grupos, cuatro asignaturas y dos aulas. La academia abre lunes, martes y miércoles, de cuatro a ocho.

Son veinte clases. Mates no puede los miércoles. Física, los martes. Inglés, los lunes. Y quien da Lengua se va a las seis. Encima de la mesa hay un folio, un lápiz y una goma.

## La pregunta

**¿Cabe todo? Y si cabe de muchas maneras, ¿con cuál te quedas?**

## La idea

Son dos preguntas, y conviene no mezclarlas:

| | Qué es | Por ejemplo |
|---|---|---|
| **Reglas** | Lo que no puede pasar | Alguien en dos aulas a la vez |
| **Deseos** | Lo que preferirías | Que nadie espere una hora entre dos clases |

Una regla se cumple o no se cumple. Un deseo **se cuenta**: cuantos menos ratos de espera, mejor. Primero se busca un horario que valga. Después, se mejora.

## Construcción

### 1 · Las reglas

Cada asignatura la da una sola persona. A la misma hora no puede haber dos clases del mismo grupo, ni dos de la misma asignatura, ni tres en total, porque solo hay dos aulas.

:::{tip} Predice
Tienes las veinte clases delante. ¿Por cuál empezarías?
:::

```{anywidget} ../widgets/horario.mjs
{"titulo":"Veinte clases","etiqueta":"1 · El horario","idea":"Cada fila es un grupo. Pon unas cuantas a mano, y mira cómo bajan los números.","grupos":["1.º","2.º","3.º","4.º","5.º"],"materias":["Mates","Física","Lengua","Inglés"],"dias":["lunes","martes","miércoles"],"horas":[16,17,18,19],"aulas":2,"nunca":{"Mates":["miércoles"],"Física":["martes"],"Lengua":[18,19],"Inglés":["lunes"]}}
```

### 2 · Por dónde empezar

Es [volver atrás](12-atras.md). Pones una clase. Si más adelante alguna no cabe, la quitas y pruebas en otro sitio:

```python
def coloca(puesto):
    faltan = [c for c in clases if c not in puesto]
    if not faltan:
        return puesto
    clase = min(faltan, key=lambda c: len(sitios(c, puesto)))
    for rato in sitios(clase, puesto):
        sale = coloca({**puesto, clase: rato})
        if sale:
            return sale
    return None
```

Lo interesante es la línea del `min`: **a qué clase le toca ahora**. Se puede ir por orden de lista, o coger la que menos sitios tiene:

| En qué orden | Veces que pone una clase |
|---|---|
| Grupo a grupo | 2 194 699 |
| Asignatura a asignatura | 6264 |
| **Primero, la que menos sitios tiene** | **20** |

Veinte clases, veinte intentos. No ha vuelto atrás ni una vez.

La que tiene pocos sitios se quedará sin ninguno si la dejas para el final. A las demás ya les saldrá algo. **Empieza por lo difícil.**

```{anywidget} ../widgets/taller.mjs
{"titulo":"El horario, en Python","etiqueta":"2 · Taller","idea":"Cambia `nunca`: que Mates tampoco pueda los lunes. Después, que Lengua solo pueda a las 16.","archivo":"datos/28/taller.json","ejemplos":["horario"]}
```

### 3 · Los deseos

El horario vale, pero tiene cuatro **huecos**: horas en las que alguien espera entre una clase y otra.

Ya sabes [mejorar algo que vale](26-casi.md). Mueve una clase, o cambia dos entre sí, y quédate con el cambio que más huecos quite. Y otra vez.

```{anywidget} ../widgets/horario.mjs
{"titulo":"Sin esperas","etiqueta":"3 · Los huecos","idea":"Ve cambio a cambio. Toca una clase para ver la semana de ese grupo, y otra vez para ver la de quien la da.","mejora":true,"grupos":["1.º","2.º","3.º","4.º","5.º"],"materias":["Mates","Física","Lengua","Inglés"],"dias":["lunes","martes","miércoles"],"horas":[16,17,18,19],"aulas":2,"nunca":{"Mates":["miércoles"],"Física":["martes"],"Lengua":[18,19],"Inglés":["lunes"]}}
```

Con tres cambios, de 4 a 0. Y esta vez sabes que es el mejor sin compararlo con nada: **menos de cero huecos no puede haber**.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Quitar huecos, en Python","etiqueta":"3 · Taller","idea":"Añade una tercera aula. ¿Con cuántos huecos empieza ahora?","archivo":"datos/28/taller.json","ejemplos":["mejora"]}
```

::::{div}
:class: afondo

### Que busque otro

Una academia puede tener sesenta clases y treinta reglas. Ahí no se escribe el programa que busca. Se escriben las reglas y los deseos, y se le dan a uno que ya está hecho, un *solver*. Hay [varios gratis](https://developers.google.com/optimization/scheduling/employee_scheduling).

Tú dices **qué** quieres, y él decide **cómo** encontrarlo. Por dentro no hay magia: prueba, vuelve atrás y [poda](13-podar.md) con un límite.

Los horarios de la última figura están calculados dos veces: con un programa que descarta todos los demás, y con un solver. En los dos salen los mismos huecos.

::::

## Conexiones

- Un horario es el [reparto en turnos](25-dificil.md) del capítulo 25, con más reglas. Es de los difíciles de verdad, aunque este haya salido a la primera.
- Las reglas son lo que pregunta [el primer capítulo](01-pregunta.md): qué vale como respuesta y qué no.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"sql","ruta":"/capitulos/proyecto-academia","texto":"Una base de datos que no deja poner a nadie en dos aulas a la vez."},{"libro":"programar","ruta":"/capitulos/decide","texto":"Qué puede decidir solo un programa, y qué tiene que esperarte a ti."}]}
```

## La grieta

Cero huecos. Se lo enseñas a las familias, y llama una de 5.º. Su hija viene el lunes para una hora. El martes, para otra.

El programa no se ha equivocado. **Nadie le había dicho que eso importaba.**

```{anywidget} ../widgets/horario.mjs
{"titulo":"Lo que no has dicho","etiqueta":"La grieta","idea":"Debajo de cada regla pone si se cumple. Pide las que te importen, y mira si todavía cabe.","archivo":"datos/28/reglas.json","grupos":["1.º","2.º","3.º","4.º","5.º"],"materias":["Mates","Física","Lengua","Inglés"],"dias":["lunes","martes","miércoles"],"horas":[16,17,18,19],"aulas":2,"nunca":{"Mates":["miércoles"],"Física":["martes"],"Lengua":[18,19],"Inglés":["lunes"]}}
```

Las tres primeras parecen razonables. Cada una cabe. Dos cualesquiera, también, y sin huecos. **Las tres juntas, no.**

Eso no lo arregla un algoritmo mejor. Hay que renunciar a una, y elegir a cuál no es trabajo del ordenador.

## Ejercicios

1. **Sin probar nada.** Te piden que ninguna clase empiece a las siete. ¿Cabrían las veinte?
2. **¿Regla o deseo?** a) Quien da Inglés trabaja los lunes en otro sitio. b) Mejor que nadie tenga tres clases seguidas. c) En un aula no caben dos grupos. d) Estaría bien acabar pronto los miércoles.
3. **Cuéntalos.** Un grupo tiene clase el lunes a las 16, a las 18 y a las 19, y el martes a las 17. ¿Cuántos huecos tiene?
4. **Otra aula.** Si alquilas una tercera, ¿cuántos grupos podrían tener clase de Lengua, como mucho?
5. **Uno más.** Se apunta otro grupo, 6.º. Son 24 clases, y hay 24 sitios. Añádelo en el primer taller. ¿Qué contesta? ¿Quiere decir que no cabe?
6. **Otra cuenta.** Para ti es peor que espere un grupo a que espere un profe. ¿Qué cambiarías en `huecos`?

::::{div}
:class: afondo

7. **Por qué las tres no.** Demuestra que las tres primeras reglas de la grieta no caben juntas. Pista: con la primera, cada grupo viene dos tardes, a dos clases cada una.
8. **¿Y con otra aula?** Alquilas la tercera. Rehaz la cuenta. ¿Podrían caber ahora?

::::

## Solucionario

1. No. Quedan tres horas, tres tardes y dos aulas: 18 sitios para 20 clases.
2. Reglas, la a y la c. Deseos, la b y la d. Pero eso lo decides tú: un deseo que importa mucho puede pasar a regla.
3. Uno, el lunes a las 17. El martes solo tiene una clase, y no espera a nadie.
4. Seis, los mismos que con dos. Solo puede a las 16 y a las 17, tres tardes, y de una en una. Lo que falta no son aulas.
5. Se para a los dos millones de pasos, sin decir nada. No ha dicho que no quepa: no le ha dado tiempo. Y cabe, hasta sin huecos. Lo ha encontrado un *solver*, en cosa de un segundo.
6. Contar dos veces los de los grupos, por ejemplo. El programa que mejora no hay que tocarlo: solo cambia lo que llamamos mejor.

::::{div}
:class: afondo

7. Hacen falta diez visitas: cinco grupos, dos tardes cada uno. Cada visita son dos clases. A última hora, los lunes solo puede dar clase Física, y los martes, Inglés. Así que en cada una de esas tardes caben siete clases, que son tres visitas. Los miércoles, con tres horas, otras tres. Son nueve, y hacían falta diez.
8. Los lunes y los martes caben nueve clases, que son cuatro visitas. Los miércoles, ocho, que son otras cuatro. Doce en total, y hacen falta diez. Que la cuenta salga no demuestra que quepa. Pero cabe, y sin huecos: lo ha encontrado el solver.

::::
