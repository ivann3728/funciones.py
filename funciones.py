
def saludar ():
    print ("Hola Mundo")
saludar ()

def saludar (nombre):
    print ("Hola Mundo")
saludar ("sergio")

def saludar (nombre,apellido):
    print ("Hola",nombre,apellido)
saludar ("Sergie","Code")

def saludar (nombre,apellido = "Code"):
    print ("Hola",nombre,apellido)
saludar ("Sergio")

def saludar (*nombres):
    print ("Hola",nombres[0],nombres[1])
saludar ("Sergie","Code")

def saludar (*nombres):
    if len (nombres) > 1:
        print ("Hola",nombres[0],nombres[1])
    else:
        print ("Hola",nombres [0])
saludar ("Sergie","Code")

    
def padre_orgulloso (nene1,nene3,nene2):
    print ("Mis hijos son:",nene1,nene2,"y",nene3)
    print ("Y el más pequeño es:",nene3)
padre_orgulloso (nene1 = "Ricardo",nene2= "Nicolás",nene3= "Juan")

def padre_orgulloso (**nenes):
    print ("Mis hijos son:",nenes ["a"],nenes ["b"],"y",nenes ["c"])
    print ("Y el más pequeño es",nenes ["c"])
padre_orgulloso (a = "Ricardo", b = "Nicolás", c = "Juan")

def mostrar_mercaderia (mercaderia):
    for item in mercaderia:
        print (item)
lista_frutas = ["Manzana", "Pera", "Banana"]
mostrar_mercaderia (lista_frutas)

def suma (a,b):
    return a + b
print (suma(2,3))

def suma (a,b):
    resultado = a + b
    return resultado
print (suma(2,3))

def suma (a,b):
    resultado = a + b   # Variable local sólo va a estar disponible dentro de la función.
    return resultado
resultado = suma (2,3)  # Variable global (está disponible de forma global).
print (resultado)

def suma (a,b):
    pass
resultado = suma (2,3)
print (resultado)

def suma (a,b):
    """Esta función sumará los dos argumentos que se pasen"""
    return a + b
resultado = suma (2,3)
print (resultado)

def devolver_cuadrado (x):
    """Devuelve el cuadrado del argumento pasado por argumento"""
    return x**2
print (devolver_cuadrado (x = 2))

def calcular_resultado (a, b, /, *, c, d):
    print (a + b+ c + d)
calcular_resultado (1, 2, c = 3 , d = 4)

def operaciones (a,b):
    suma = a+b
    resta = a-b
    multiplicacion = a*b
    division = a/b
    return [suma,resta,multiplicacion,division]
print (operaciones (4,2))

# RECURSION y DOCUMENTANCION:

# RECURSION: Es la técnica donde una función se llama así mismo dentro de la definición.

def suma_naturales (n):
    if n == 1:
        return 1
    else:
        return n + suma_naturales (n-1)
print (suma_naturales (5))

def factorial (n):
    if n == 0:
        return 1
    else:
        return n * factorial (n-1)
print (factorial (5))

def contador (n):
    print (n)
    n += 1
    if n < 10:
       contador (n)
contador (1)

# DOCUMENTACION de FUNCIONES: Los docstrings son cadenas de documentación colocadas en la parte superior de una función para describir su propósito.

def suma (a,b):
    """
    Esta función suma dos números y devuelve el resultado.

    Args:
        a (int): El primer número a sumar.
        b (int): El segundo número a sumar.
    
    Returns:
        int: La suma de los dos números.
    """
    return a + b
print (suma.__doc__)

def resta (c,d):
    """
    Esta función resta dos números y devuelve el resultado.

    Args:
        c (int): El primer número es el minuendo.
        d (int): El segundo número es el sustraendo.

    Returns:
        int: La diferencia de los dos números.
    """
    return c - d
print (resta.__doc__)

# FUNCIONES LAMBDAS: Las funciones Lambdas, también conocidas como funciones anónimas, que pueden definirse en una línea de código.

def duplicar (num):
    return num * 2
print (duplicar (5))

duplicar_lambda = lambda num : num * 2  
print (duplicar_lambda (5))

def multiplicar (a,b):
    return a * b
print (multiplicar (5,4))

multiplicar_lambda = lambda a,b: a*b
print (multiplicar (5,4))

def cuadrado (num):
    return num * num
print (cuadrado (3))

cuadrado_lambda = lambda num: num * num
print (cuadrado (3))

def operaciones (operacion):
    if operacion == "suma":
        return lambda x,y : x + y
    elif operacion == "resta":
        return lambda x,y : x - y
    elif operacion == "mulplicacion":
        return lambda x,y : x * y
    else:
        return lambda x,y : x / y
suma = operaciones ("suma")
print (suma (2,5))

def multiplicador (n):
    return lambda x : x * n
triplicar = multiplicador (3)
print (triplicar (5))

estudiantes = [{"nombre": "Juan", "edad":20},
               {"nombre": "María", "edad":25},
               {"nombre": "Pedro", "edad":22}
]
estudiantes_ordenados = sorted (estudiantes, key = lambda x : x ["edad"])
print (estudiantes_ordenados)

# FUNDAMENTOS como ARGUMENTO: Funciona como argumento de otras funciones.

# CALLBACKS

def aplicar_funcion (func,valor):
    return func (valor)

def cuadrado (x):
    return x * x

def cubo (x):
    return x * x * x

print (aplicar_funcion (cuadrado,3))

print (aplicar_funcion (cubo,3))

# FUNCIONES de ORDEN SUPERIOR: 

# MAP: Toma una función y un itrerable como argumentos, y aplica la función a cada elemento del iterable.

def cuadrado (x):
    return x * x
numeros = [1,2,3,4,5]
cuadrados = list (map(cuadrado,numeros))
print (cuadrados)

# FILTER:  Toma una función que devuelve True o False, y un iterable y devuelve sólo los elementos que devuelvan True coomo argumento de la función.

def es_par (x):
    return x / 2 == 0
pares = list (filter (es_par,numeros))
print (pares)

# REDUCE: Toma una función que reciba dos argumentos y un iterable, y aplica la función acumulativa a los elementos del iterable.

from functools import reduce

def suma (x,y):
    return x + y
sumatoria = reduce (suma,numeros)
print (sumatoria)

numeros = [1,2,3,4,5]
cuadrados = list (map(lambda x: x * x, numeros))
print (cuadrados)

numeros = [1, 2, 3, 4, 5]
pares = list(filter(lambda x: x % 2 == 0, numeros))
print(pares)

# CLOSURE FUNCTIONS: Tratamiento especial de funciones.

def exterior (x):
    def interior (y):
        return x + y
    return interior

# Creamos una clausura llamando a la función EXTERIOR.

clausura = exterior (10)

# Ahora cuando llamemos a la función clausura va RECORDAR el valor que le dimos.

resultado = clausura (5)
print (resultado)

# DECORADORES y ENVOLTORIOS:

# Decorador y Wrapper:

def decorador(funcion):
    def envoltorio():
        print("Esta funcionalidad se dispararía antes de la función que nos pasen por argumento")
        funcion()
        print("Esta funcionalidad se dispararía después de la función que nos pasen por argumento")
    return envoltorio

def saludar():
    print("Hola, estoy saludando")

saludo_decorado = decorador(saludar)
saludo_decorado()





