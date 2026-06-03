# Proyecto 3: Katas Python

Repositorio con los 40 ejercicios (katas) de Python del Proyecto 3.

## Estructura

```
proyecto3-katas-python/
├── katas_python.py   ← todos los ejercicios resueltos
└── README.md
```

## Contenido de katas_python.py

| Kata | Descripción | Concepto clave |
|------|-------------|----------------|
| 1 | Frecuencia de letras en una cadena | dict, bucles |
| 2 | Doble de cada valor de una lista | `map()` |
| 3 | Filtrar palabras que contienen una palabra objetivo | list comprehension |
| 4 | Diferencia entre dos listas | `map()` |
| 5 | Media y estado (aprobado/suspenso) | tuplas, parámetros opcionales |
| 6 | Factorial recursivo | recursividad |
| 7 | Lista de tuplas a lista de strings | `map()` |
| 8 | Dividir dos números con manejo de excepciones | `try/except` |
| 9 | Filtrar mascotas prohibidas en España | `filter()` |
| 10 | Promedio con excepción personalizada | excepciones personalizadas |
| 11 | Pedir edad con validación de rango | `try/except`, `ValueError` |
| 12 | Longitud de cada palabra de una frase | `map()` |
| 13 | Tuplas (mayúscula, minúscula) sin repetidos | `map()`, `set()` |
| 14 | Palabras que empiezan por una letra | `filter()` |
| 15 | Sumar 3 a cada elemento | `lambda`, `map()` |
| 16 | Palabras más largas que n | `filter()` |
| 17 | Lista de dígitos a número entero | `reduce()` |
| 18 | Estudiantes con calificación ≥ 90 | `filter()`, lista de dicts |
| 19 | Filtrar números impares | `lambda`, `filter()` |
| 20 | Filtrar solo enteros de una lista mixta | `filter()`, `isinstance()` |
| 21 | Cubo de un número | `lambda` |
| 22 | Producto total de una lista | `reduce()` |
| 23 | Concatenar lista de palabras | `reduce()` |
| 24 | Diferencia total acumulativa | `reduce()` |
| 25 | Contar caracteres de una cadena | `len()` |
| 26 | Resto de la división entre dos números | `lambda` |
| 27 | Promedio simple de una lista | funciones básicas |
| 28 | Primer elemento duplicado en una lista | `set()`, bucle |
| 29 | Enmascarar valor excepto los últimos 4 caracteres | strings |
| 30 | Comprobar si dos palabras son anagramas | `sorted()` |
| 31 | Buscar nombre en lista con excepción si no existe | `input()`, excepciones |
| 32 | Buscar empleado y devolver su puesto | funciones, listas de dicts |
| 33 | Sumar elementos correspondientes de dos listas | `lambda`, `map()` |
| 34 | Clase `Arbol` con tronco y ramas | POO |
| 35 | Clase `UsuarioBanco` con operaciones bancarias | POO, excepciones |
| 36 | Función `procesar_texto` con `*args` | funciones avanzadas, `*args` |
| 37 | Indicar si es día, tarde o noche según la hora | condicionales |
| 38 | Calificación en texto según nota numérica | condicionales |
| 39 | Calcular el área de figuras geométricas | `math`, tuplas |
| 40 | Calcular precio final con cupón de descuento | `input()`, condicionales |

## Cómo ejecutar

```bash
python3 katas_python.py
```

Esto ejecuta automáticamente todos los casos de uso de las katas que no requieren input del usuario. Las katas 8, 11, 31 y 40 piden datos por consola; para probarlas, descomenta sus llamadas al final del archivo.

## Requisitos

- Python 3.6 o superior
- Módulos estándar: `functools` (para `reduce`), `math` (para `π`)
