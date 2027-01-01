# Mirar y ver · Algoritmos · cómo piensa un problema

Libro interactivo de la colección [«Mirar y ver»](https://mirar-y-ver.antonychanes.com), de Antonio Chanes Espigares (AC Institut). Se lee en <https://algoritmos.antonychanes.com>.

Un algoritmo es una manera de resolver un problema que no depende de la suerte. El libro enseña a encontrarla: qué probar primero, cuánto cuesta cada idea y cómo saber si te puedes fiar. Basta con saber lo justo de Python.

Son 30 capítulos en siete partes.

## Cómo se mide

No se mide en segundos. Se cuentan **pasos**: las líneas del programa que se ejecutan. Las cuenta Python mientras el programa corre, y por eso salen lo mismo en cualquier ordenador.

## De dónde salen los resultados

Nada se escribe a mano. Los programas están en `programas/`, uno por archivo, y son los mismos que se leen en el libro. Los visualizadores enseñan lo que pasó al ejecutarlos, o hacen la cuenta en la propia página.

| Archivo | Qué hace |
|---|---|
| `programas/` | Los programas del libro, por capítulo |
| `herramientas/datos.py`, `datos1.py`, `datos2.py`, `datos3.py`, `datos4.py`, `datos5.py`, `datos6.py`, `datos7.py` | Los ejecutan, cuentan los pasos y guardan lo que pasa en `datos/` |
| `herramientas/comprobar.py` | Vuelve a hacer todas las cuentas y mira que el texto diga lo mismo. Si algo no cuadra, el libro no se publica |
| `herramientas/motor.py` | Descarga el Python que corre en la página ([Pyodide](https://pyodide.org)) y comprueba que es el que tiene que ser |
| `herramientas/vista.py` | Junta el libro en una sola página para enseñarlo |
| `textos/` | El *Quijote*, de dominio público: de él salen las palabras del corrector |
| `widgets/` | Los visualizadores. Comparten `base.mjs` |

## Construirlo

```bash
npm ci
npx myst build --html
```

El flujo `.github/workflows/publicar.yml` lo comprueba, lo construye y lo publica con cada cambio en `main`.

## Versiones

Cada versión numerada se publica como *release* y queda archivada en Zenodo con su DOI. Antes de cada una se cambia `version` en `CITATION.cff`, en `.zenodo.json` y en `package.json`, y se ejecuta `herramientas/comprobar.py`, que mira que las tres digan lo mismo.

## Licencia

[CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es), con el texto completo en `LICENSE`. Los programas escritos para el libro pueden copiarse, modificarse y compartirse libremente para aprender o enseñar. © Antonio Chanes Espigares · AC Institut.
