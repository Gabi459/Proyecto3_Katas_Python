# =============================================================================
# Proyecto 3 - Katas Python
# Autor: Gabriel Martín Lafuente
# =============================================================================

from functools import reduce
import math


# =============================================================================
# KATA 1
# Escribe una función que reciba una cadena de texto como parámetro y devuelva
# un diccionario con las frecuencias de cada letra. Los espacios no cuentan.
# =============================================================================
def frecuencia_letras(texto):
    """Devuelve un diccionario con la frecuencia de cada letra del texto."""
    texto = texto.replace(" ", "").lower()  # eliminamos espacios y unificamos a minúsculas
    resultado = {}
    for letra in texto:
        # .get(letra, 0) devuelve 0 si la letra no existe aún en el diccionario
        resultado[letra] = resultado.get(letra, 0) + 1
    return resultado


# =============================================================================
# KATA 2
# Dada una lista de números, obtén una nueva lista con el doble de cada valor.
# Usa la función map().
# =============================================================================
def doble_lista(lista):
    """Devuelve una lista con cada valor multiplicado por 2."""
    return list(map(lambda x: x * 2, lista))


# =============================================================================
# KATA 3
# Escribe una función que tome una lista de palabras y una palabra objetivo.
# Devuelve las palabras de la lista que contengan la palabra objetivo.
# =============================================================================
def filtrar_palabras(lista, objetivo):
    """Devuelve palabras que contienen el texto objetivo."""
    return [p for p in lista if objetivo in p]


# =============================================================================
# KATA 4
# Genera una función que calcule la diferencia entre los valores de dos listas.
# Usa la función map().
# =============================================================================
def diferencia_listas(l1, l2):
    """Resta elemento a elemento dos listas de igual longitud."""
    return list(map(lambda x, y: x - y, l1, l2))


# =============================================================================
# KATA 5
# Escribe una función que tome una lista de números y un valor opcional
# nota_aprobado (por defecto 5). Devuelve una tupla con la media y el estado.
# =============================================================================
def media_estado(lista, nota_aprobado=5):
    """Calcula la media y determina si es 'aprobado' o 'suspenso'."""
    media = sum(lista) / len(lista)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return (media, estado)


# =============================================================================
# KATA 6
# Escribe una función que calcule el factorial de un número de forma recursiva.
# =============================================================================
def factorial(n):
    """Calcula el factorial de n de manera recursiva."""
    if n == 0 or n == 1:  # caso base: factorial de 0 y 1 es 1
        return 1
    return n * factorial(n - 1)  # caso recursivo: n * factorial(n-1)


# =============================================================================
# KATA 7
# Genera una función que convierta una lista de tuplas a una lista de strings.
# Usa la función map().
# =============================================================================
def tuplas_a_string(lista):
    """Convierte cada tupla de la lista en su representación string."""
    return list(map(lambda t: str(t), lista))


# =============================================================================
# KATA 8
# Escribe un programa que pida dos números e intente dividirlos.
# Maneja las excepciones: valor no numérico y división por cero.
# =============================================================================
def dividir():
    """Pide dos números al usuario y muestra su división, controlando errores."""
    try:
        a = float(input("Número 1: "))
        b = float(input("Número 2: "))
        resultado = a / b
        print(f"División exitosa: {a} / {b} = {resultado}")
    except ZeroDivisionError:
        print("Error: no se puede dividir entre cero.")
    except ValueError:
        print("Error: el valor introducido no es numérico.")


# =============================================================================
# KATA 9
# Escribe una función que tome una lista de mascotas y devuelva una nueva lista
# excluyendo las mascotas prohibidas en España. Usa filter().
# =============================================================================
MASCOTAS_PROHIBIDAS = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]

def mascotas_permitidas(lista):
    """Filtra y devuelve solo las mascotas no prohibidas en España."""
    return list(filter(lambda x: x not in MASCOTAS_PROHIBIDAS, lista))


# =============================================================================
# KATA 10
# Escribe una función que calcule el promedio de una lista. Si la lista está
# vacía, lanza una excepción personalizada.
# =============================================================================
class ListaVaciaError(Exception):
    """Excepción personalizada para listas vacías."""
    pass

def promedio(lista):
    """Calcula el promedio de una lista; lanza ListaVaciaError si está vacía."""
    if not lista:
        raise ListaVaciaError("No se puede calcular el promedio de una lista vacía.")
    return sum(lista) / len(lista)


# =============================================================================
# KATA 11
# Escribe un programa que pida la edad del usuario. Maneja excepciones si el
# valor no es numérico o está fuera del rango [0, 120].
# =============================================================================
def pedir_edad():
    """Solicita la edad al usuario y valida que sea un número entre 0 y 120."""
    try:
        edad = int(input("Introduce tu edad: "))
        if edad < 0 or edad > 120:
            # Lanzamos ValueError manualmente si está fuera de rango
            raise ValueError("La edad debe estar entre 0 y 120.")
        print(f"Edad registrada: {edad}")
        return edad
    except ValueError as e:
        print(f"Error: {e}")


# =============================================================================
# KATA 12
# Genera una función que, al recibir una frase, devuelva una lista con la
# longitud de cada palabra. Usa map().
# =============================================================================
def longitudes(frase):
    """Devuelve una lista con el número de caracteres de cada palabra."""
    return list(map(len, frase.split()))


# =============================================================================
# KATA 13
# Genera una función que, para un conjunto de caracteres, devuelva una lista
# de tuplas con cada letra en mayúsculas y minúsculas (sin repetidos). Usa map().
# =============================================================================
def letras_tuplas(conjunto):
    """Devuelve tuplas (MAYÚSCULA, minúscula) para cada carácter único."""
    # set() elimina los duplicados antes de aplicar map
    return list(map(lambda x: (x.upper(), x.lower()), set(conjunto)))


# =============================================================================
# KATA 14
# Crea una función que retorne las palabras de una lista que comiencen con
# una letra específica. Usa filter().
# =============================================================================
def empieza_con(lista, letra):
    """Filtra las palabras que empiezan por la letra indicada."""
    return list(filter(lambda x: x.startswith(letra), lista))


# =============================================================================
# KATA 15
# Crea una función lambda que sume 3 a cada número de una lista dada.
# =============================================================================
sumar3 = lambda lista: list(map(lambda x: x + 3, lista))


# =============================================================================
# KATA 16
# Escribe una función que tome un texto y un entero n, y devuelva todas las
# palabras que sean más largas que n. Usa filter().
# =============================================================================
def palabras_largas(texto, n):
    """Devuelve las palabras del texto que tienen más de n caracteres."""
    return list(filter(lambda x: len(x) > n, texto.split()))


# =============================================================================
# KATA 17
# Crea una función que tome una lista de dígitos y devuelva el número
# correspondiente. Ej: [5,7,2] → 572. Usa reduce().
# =============================================================================
def lista_a_num(lista):
    """Convierte una lista de dígitos en el número entero que representan."""
    # Multiplicamos el acumulado por 10 y sumamos el siguiente dígito
    return reduce(lambda x, y: x * 10 + y, lista)


# =============================================================================
# KATA 18
# Crea una lista de diccionarios con estudiantes (nombre, edad, calificación)
# y usa filter para extraer los que tienen calificación >= 90.
# =============================================================================
estudiantes = [
    {"nombre": "Ana",    "edad": 20, "calificacion": 95},
    {"nombre": "Luis",   "edad": 22, "calificacion": 85},
    {"nombre": "Marta",  "edad": 21, "calificacion": 92},
    {"nombre": "Carlos", "edad": 23, "calificacion": 78},
]

def mejores_estudiantes():
    """Devuelve los estudiantes con calificación mayor o igual a 90."""
    return list(filter(lambda x: x["calificacion"] >= 90, estudiantes))


# =============================================================================
# KATA 19
# Crea una función lambda que filtre los números impares de una lista.
# =============================================================================
impares = lambda lista: list(filter(lambda x: x % 2 != 0, lista))


# =============================================================================
# KATA 20
# Para una lista con integers y strings, obtén solo los valores int. Usa filter().
# =============================================================================
def solo_ints(lista):
    """Filtra y devuelve únicamente los elementos de tipo int."""
    return list(filter(lambda x: isinstance(x, int), lista))


# =============================================================================
# KATA 21
# Crea una función que calcule el cubo de un número mediante una lambda.
# =============================================================================
cubo = lambda x: x ** 3


# =============================================================================
# KATA 22
# Dada una lista numérica, obtén el producto total de los valores. Usa reduce().
# =============================================================================
def producto(lista):
    """Multiplica todos los elementos de la lista y devuelve el resultado."""
    return reduce(lambda x, y: x * y, lista)


# =============================================================================
# KATA 23
# Concatena una lista de palabras. Usa reduce().
# =============================================================================
def concatenar(lista):
    """Une todas las palabras de la lista en una sola cadena separada por espacios."""
    return reduce(lambda x, y: x + " " + y, lista)


# =============================================================================
# KATA 24
# Calcula la diferencia total en los valores de una lista. Usa reduce().
# =============================================================================
def diferencia_total(lista):
    """Resta de forma acumulativa todos los elementos de la lista."""
    return reduce(lambda x, y: x - y, lista)


# =============================================================================
# KATA 25
# Crea una función que cuente el número de caracteres en una cadena de texto.
# =============================================================================
def contar_caracteres(texto):
    """Devuelve el número total de caracteres del texto."""
    return len(texto)


# =============================================================================
# KATA 26
# Crea una función lambda que calcule el resto de la división entre dos números.
# =============================================================================
resto = lambda a, b: a % b


# =============================================================================
# KATA 27
# Crea una función que calcule el promedio de una lista de números.
# =============================================================================
def promedio_simple(lista):
    """Calcula y devuelve el promedio de los elementos de la lista."""
    return sum(lista) / len(lista)


# =============================================================================
# KATA 28
# Crea una función que busque y devuelva el primer elemento duplicado.
# =============================================================================
def primer_duplicado(lista):
    """Encuentra y devuelve el primer elemento que aparece más de una vez."""
    vistos = set()
    for x in lista:
        if x in vistos:  # si ya lo hemos visto antes, es el primer duplicado
            return x
        vistos.add(x)
    return None  # devuelve None si no hay duplicados


# =============================================================================
# KATA 29
# Crea una función que convierta una variable en string y enmascare todos los
# caracteres con '#' excepto los últimos cuatro.
# =============================================================================
def enmascarar(valor):
    """Enmascara todos los caracteres excepto los últimos 4 con '#'."""
    s = str(valor)
    if len(s) <= 4:
        return s  # si tiene 4 o menos caracteres, no enmascaramos nada
    return "#" * (len(s) - 4) + s[-4:]


# =============================================================================
# KATA 30
# Crea una función que determine si dos palabras son anagramas.
# =============================================================================
def anagrama(a, b):
    """Devuelve True si las dos palabras son anagramas entre sí."""
    # sorted() ordena las letras; si el resultado es igual, son anagramas
    return sorted(a.lower()) == sorted(b.lower())


# =============================================================================
# KATA 31
# Crea una función que solicite una lista de nombres y luego un nombre a buscar.
# Si no está en la lista, lanza una excepción.
# =============================================================================
def buscar_nombre():
    """Pide una lista de nombres al usuario y busca uno en ella."""
    lista = [n.strip() for n in input("Nombres separados por coma: ").split(",")]
    nombre = input("Nombre a buscar: ").strip()
    if nombre in lista:
        print(f"'{nombre}' fue encontrado en la lista.")
    else:
        raise Exception(f"'{nombre}' no se encuentra en la lista.")


# =============================================================================
# KATA 32
# Crea una función que busque un nombre en una lista de empleados y devuelva
# su puesto, o un mensaje indicando que no trabaja aquí.
# =============================================================================
def buscar_empleado(nombre, empleados):
    """Busca el nombre en la lista de empleados y devuelve su puesto."""
    for e in empleados:
        if e["nombre"] == nombre:
            return e["puesto"]
    return "Esta persona no trabaja aquí."


# =============================================================================
# KATA 33
# Crea una función lambda que sume elementos correspondientes de dos listas.
# =============================================================================
sumar_listas = lambda l1, l2: list(map(lambda x, y: x + y, l1, l2))


# =============================================================================
# KATA 34
# Crea la clase Arbol con atributos tronco y ramas, y los métodos:
# crecer_tronco, nueva_rama, crecer_ramas, quitar_rama, info_arbol.
# =============================================================================
class Arbol:
    """Representa un árbol con un tronco y una lista de ramas."""

    def __init__(self):
        self.tronco = 1   # longitud inicial del tronco
        self.ramas = []   # lista vacía; cada elemento es la longitud de una rama

    def crecer_tronco(self):
        """Aumenta la longitud del tronco en una unidad."""
        self.tronco += 1

    def nueva_rama(self):
        """Añade una nueva rama de longitud 1."""
        self.ramas.append(1)

    def crecer_ramas(self):
        """Aumenta en una unidad la longitud de todas las ramas existentes."""
        self.ramas = [r + 1 for r in self.ramas]

    def quitar_rama(self, pos):
        """Elimina la rama en la posición indicada (si existe)."""
        if 0 <= pos < len(self.ramas):
            self.ramas.pop(pos)
        else:
            print(f"Posición {pos} fuera de rango.")

    def info_arbol(self):
        """Devuelve una tupla con (longitud tronco, número de ramas, longitudes)."""
        return (self.tronco, len(self.ramas), self.ramas)


# =============================================================================
# KATA 35
# Crea la clase UsuarioBanco con nombre, saldo y cuenta corriente.
# Métodos: retirar_dinero, transferir_dinero, agregar_dinero.
# =============================================================================
class UsuarioBanco:
    """Representa a un usuario de un banco con nombre, saldo y cuenta corriente."""

    def __init__(self, nombre, saldo, cuenta):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta = cuenta  # True si tiene cuenta corriente, False si no

    def agregar_dinero(self, cantidad):
        """Aumenta el saldo del usuario en la cantidad indicada."""
        self.saldo += cantidad
        print(f"{self.nombre} recibe {cantidad}€. Saldo actual: {self.saldo}€")

    def retirar_dinero(self, cantidad):
        """Resta la cantidad del saldo; lanza error si no hay saldo suficiente."""
        if cantidad > self.saldo:
            raise Exception(f"{self.nombre} no tiene saldo suficiente.")
        self.saldo -= cantidad
        print(f"{self.nombre} retira {cantidad}€. Saldo actual: {self.saldo}€")

    def transferir_dinero(self, otro, cantidad):
        """Transfiere una cantidad desde este usuario a otro."""
        if cantidad > self.saldo:
            raise Exception(f"{self.nombre} no puede transferir {cantidad}€: saldo insuficiente.")
        self.saldo -= cantidad
        otro.saldo += cantidad
        print(f"{self.nombre} transfiere {cantidad}€ a {otro.nombre}.")
        print(f"  → {self.nombre}: {self.saldo}€  |  {otro.nombre}: {otro.saldo}€")


# =============================================================================
# KATA 36
# Crea una función procesar_texto que procese un texto según la opción:
# "contar", "reemplazar" o "eliminar".
# =============================================================================
def _contar_palabras(texto):
    """Cuenta cuántas veces aparece cada palabra en el texto."""
    resultado = {}
    for palabra in texto.split():
        resultado[palabra] = resultado.get(palabra, 0) + 1
    return resultado

def _reemplazar_palabras(texto, original, nueva):
    """Sustituye todas las apariciones de original por nueva en el texto."""
    return texto.replace(original, nueva)

def _eliminar_palabra(texto, palabra):
    """Elimina todas las apariciones de una palabra del texto."""
    return " ".join([p for p in texto.split() if p != palabra])

def procesar_texto(texto, opcion, *args):
    """
    Función principal de procesamiento de texto.
    Opciones:
      - 'contar'     → devuelve dict con frecuencias de palabras
      - 'reemplazar' → args = (palabra_original, palabra_nueva)
      - 'eliminar'   → args = (palabra_a_eliminar,)
    """
    if opcion == "contar":
        return _contar_palabras(texto)
    elif opcion == "reemplazar":
        return _reemplazar_palabras(texto, *args)
    elif opcion == "eliminar":
        return _eliminar_palabra(texto, *args)
    else:
        raise ValueError(f"Opción '{opcion}' no reconocida.")


# =============================================================================
# KATA 37
# Genera un programa que indique si es de noche, de día o de tarde según la
# hora proporcionada por el usuario.
# =============================================================================
def momento_dia(hora):
    """Devuelve 'día', 'tarde' o 'noche' según la hora (0-23)."""
    if 6 <= hora < 12:
        return "día"
    elif 12 <= hora < 20:
        return "tarde"
    else:
        return "noche"


# =============================================================================
# KATA 38
# Escribe un programa que determine la calificación en texto según la numérica.
# 0-69: insuficiente | 70-79: bien | 80-89: muy bien | 90-100: excelente
# =============================================================================
def calificacion(nota):
    """Convierte una nota numérica en su equivalente textual."""
    if nota < 70:
        return "insuficiente"
    elif nota < 80:
        return "bien"
    elif nota < 90:
        return "muy bien"
    else:
        return "excelente"


# =============================================================================
# KATA 39
# Escribe una función que tome figura y datos y calcule el área.
# Figuras: "rectangulo", "circulo", "triangulo".
# =============================================================================
def area(figura, datos):
    """
    Calcula el área de una figura geométrica.
    - rectangulo: datos = (base, altura)
    - circulo:    datos = (radio,)
    - triangulo:  datos = (base, altura)
    """
    if figura == "rectangulo":
        return datos[0] * datos[1]
    elif figura == "circulo":
        return math.pi * datos[0] ** 2
    elif figura == "triangulo":
        return (datos[0] * datos[1]) / 2
    else:
        raise ValueError(f"Figura '{figura}' no reconocida.")


# =============================================================================
# KATA 40
# Programa que calcula el precio final de una compra aplicando un cupón de
# descuento si el usuario lo tiene. Usa if/elif/else.
# =============================================================================
def compra():
    """Calcula el precio final de una compra, aplicando descuento si hay cupón."""
    try:
        precio = float(input("Introduce el precio original del artículo: "))
        if precio < 0:
            print("El precio no puede ser negativo.")
            return

        tiene_cupon = input("¿Tienes un cupón de descuento? (si/no): ").strip().lower()

        if tiene_cupon == "si":
            descuento = float(input("Introduce el valor del cupón: "))
            if descuento > 0:
                precio -= descuento
                print(f"Descuento aplicado. Precio final: {precio:.2f}€")
            else:
                print("El cupón no es válido (debe ser mayor que 0).")
                print(f"Precio final sin descuento: {precio:.2f}€")
        elif tiene_cupon == "no":
            print(f"Precio final: {precio:.2f}€")
        else:
            print("Respuesta no válida. Introduce 'si' o 'no'.")

    except ValueError:
        print("Error: introduce un valor numérico válido.")


# =============================================================================
# CASOS DE USO — Se ejecutan solo al correr este archivo directamente
# =============================================================================
if __name__ == "__main__":

    print("=" * 60)
    print("CASOS DE USO")
    print("=" * 60)

    # Kata 1
    print("\n[Kata 1] Frecuencia de letras en 'hola mundo':")
    print(frecuencia_letras("hola mundo"))

    # Kata 2
    print("\n[Kata 2] Doble de [1, 2, 3, 4]:")
    print(doble_lista([1, 2, 3, 4]))

    # Kata 3
    print("\n[Kata 3] Palabras con 'an' en ['manzana','pera','banana','uva']:")
    print(filtrar_palabras(["manzana", "pera", "banana", "uva"], "an"))

    # Kata 4
    print("\n[Kata 4] Diferencia entre [10,5,8] y [3,2,1]:")
    print(diferencia_listas([10, 5, 8], [3, 2, 1]))

    # Kata 5
    print("\n[Kata 5] Media y estado de [4, 6, 7]:")
    print(media_estado([4, 6, 7]))

    # Kata 6
    print("\n[Kata 6] Factorial de 6:")
    print(factorial(6))

    # Kata 7
    print("\n[Kata 7] Tuplas a string [(1,2),(3,4)]:")
    print(tuplas_a_string([(1, 2), (3, 4)]))

    # Kata 9
    print("\n[Kata 9] Mascotas permitidas de ['Perro','Mapache','Gato','Oso']:")
    print(mascotas_permitidas(["Perro", "Mapache", "Gato", "Oso"]))

    # Kata 10
    print("\n[Kata 10] Promedio de [10, 20, 30]:")
    print(promedio([10, 20, 30]))
    try:
        promedio([])
    except ListaVaciaError as e:
        print(f"  Excepción capturada: {e}")

    # Kata 12
    print("\n[Kata 12] Longitudes de 'hola mundo cruel':")
    print(longitudes("hola mundo cruel"))

    # Kata 13
    print("\n[Kata 13] Tuplas may/min de ['a','b','a','c']:")
    print(letras_tuplas(["a", "b", "a", "c"]))

    # Kata 14
    print("\n[Kata 14] Palabras que empiezan por 'p' en ['pera','manzana','piña','uva']:")
    print(empieza_con(["pera", "manzana", "piña", "uva"], "p"))

    # Kata 15
    print("\n[Kata 15] Sumar 3 a [1, 2, 3]:")
    print(sumar3([1, 2, 3]))

    # Kata 16
    print("\n[Kata 16] Palabras más largas que 4 en 'hola mundo maravilloso':")
    print(palabras_largas("hola mundo maravilloso", 4))

    # Kata 17
    print("\n[Kata 17] Lista [5,7,2] a número:")
    print(lista_a_num([5, 7, 2]))

    # Kata 18
    print("\n[Kata 18] Estudiantes con nota >= 90:")
    print(mejores_estudiantes())

    # Kata 19
    print("\n[Kata 19] Impares de [1,2,3,4,5,6]:")
    print(impares([1, 2, 3, 4, 5, 6]))

    # Kata 20
    print("\n[Kata 20] Solo ints de [1,'hola',2,True,'bye',4]:")
    # Nota: bool es subclase de int en Python, por eso filtramos también True/False
    print(solo_ints([1, "hola", 2, "bye", 4]))

    # Kata 21
    print("\n[Kata 21] Cubo de 4:")
    print(cubo(4))

    # Kata 22
    print("\n[Kata 22] Producto de [2,3,4]:")
    print(producto([2, 3, 4]))

    # Kata 23
    print("\n[Kata 23] Concatenar ['Hola','que','tal']:")
    print(concatenar(["Hola", "que", "tal"]))

    # Kata 24
    print("\n[Kata 24] Diferencia total de [100, 10, 5, 3]:")
    print(diferencia_total([100, 10, 5, 3]))

    # Kata 25
    print("\n[Kata 25] Caracteres en 'Python mola':")
    print(contar_caracteres("Python mola"))

    # Kata 26
    print("\n[Kata 26] Resto de 17 entre 5:")
    print(resto(17, 5))

    # Kata 27
    print("\n[Kata 27] Promedio de [10, 20, 30, 40]:")
    print(promedio_simple([10, 20, 30, 40]))

    # Kata 28
    print("\n[Kata 28] Primer duplicado en [1,3,4,2,3,5,1]:")
    print(primer_duplicado([1, 3, 4, 2, 3, 5, 1]))

    # Kata 29
    print("\n[Kata 29] Enmascarar 1234567890:")
    print(enmascarar(1234567890))

    # Kata 30
    print("\n[Kata 30] ¿'roma' y 'amor' son anagramas?:")
    print(anagrama("roma", "amor"))

    # Kata 32
    print("\n[Kata 32] Buscar empleado 'Laura':")
    empleados = [
        {"nombre": "Laura", "puesto": "Diseñadora"},
        {"nombre": "Pedro", "puesto": "Desarrollador"},
    ]
    print(buscar_empleado("Laura", empleados))
    print(buscar_empleado("Ana", empleados))

    # Kata 33
    print("\n[Kata 33] Sumar listas [1,2,3] y [4,5,6]:")
    print(sumar_listas([1, 2, 3], [4, 5, 6]))

    # -----------------------------------------------------------------
    # KATA 34 — Caso de uso completo de la clase Arbol
    # -----------------------------------------------------------------
    print("\n[Kata 34] Caso de uso de la clase Arbol:")
    a = Arbol()                    # a. Crear el árbol
    a.crecer_tronco()              # b. Crecer tronco una unidad
    a.nueva_rama()                 # c. Añadir una rama
    a.crecer_ramas()               # d. Crecer todas las ramas
    a.nueva_rama()                 # e. Añadir dos ramas más
    a.nueva_rama()
    a.quitar_rama(1)               # f. Retirar la rama en posición 1 (índice 0-based)
    print(a.info_arbol())          # g. Información del árbol

    # -----------------------------------------------------------------
    # KATA 35 — Caso de uso completo de UsuarioBanco
    # -----------------------------------------------------------------
    print("\n[Kata 35] Caso de uso de UsuarioBanco:")
    alicia = UsuarioBanco("Alicia", 100, True)   # a. Crear Alicia con 100€
    bob    = UsuarioBanco("Bob",     50, True)    # a. Crear Bob con 50€
    bob.agregar_dinero(20)                        # b. Bob recibe 20€ → saldo: 70€
    bob.transferir_dinero(alicia, 60)             # c. Bob transfiere 60€ a Alicia (máx. disponible)
    alicia.retirar_dinero(50)                     # d. Alicia retira 50€

    # -----------------------------------------------------------------
    # KATA 36 — Caso de uso completo de procesar_texto
    # -----------------------------------------------------------------
    print("\n[Kata 36] Caso de uso de procesar_texto:")
    texto_prueba = "el gato come el pescado y el gato duerme"
    print("  Contar:", procesar_texto(texto_prueba, "contar"))
    print("  Reemplazar 'gato' por 'perro':", procesar_texto(texto_prueba, "reemplazar", "gato", "perro"))
    print("  Eliminar 'el':", procesar_texto(texto_prueba, "eliminar", "el"))

    # Kata 37
    print("\n[Kata 37] Momento del día a las 8h, 15h, 22h:")
    for h in [8, 15, 22]:
        print(f"  Hora {h}h → {momento_dia(h)}")

    # Kata 38
    print("\n[Kata 38] Calificaciones:")
    for n in [55, 74, 83, 97]:
        print(f"  {n} → {calificacion(n)}")

    # Kata 39
    print("\n[Kata 39] Áreas:")
    print("  Rectángulo 5x3:", area("rectangulo", (5, 3)))
    print("  Círculo r=4:", round(area("circulo", (4,)), 4))
    print("  Triángulo b=6 h=4:", area("triangulo", (6, 4)))

    print("\n" + "=" * 60)
    print("Katas 8, 11, 31 y 40 requieren input del usuario.")
    print("Descomenta las llamadas si quieres probarlas:")
    print("  dividir()")
    print("  pedir_edad()")
    print("  buscar_nombre()")
    print("  compra()")
    print("=" * 60)
