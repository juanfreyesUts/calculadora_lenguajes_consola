import sys
from itertools import product

# Estructura de menú
def menu_principal():
    while True:
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Alfabetos")
        print("2. Cadenas")
        print("3. Lenguajes")
        print("4. Salir")

        opcion = input("Elija una opción (1-4): ")

        if opcion == "1":
            menu_alfabetos()
        elif opcion == "2":
            menu_cadenas()
        elif opcion == "3":
            menu_lenguajes()
        elif opcion == "4":
            print("Cerrando el programa...")
            sys.exit()
        else:
            print("Opción invalida.")

def menu_alfabetos():
    while True:
        print("\n=== MENÚ ALFABETOS ===")
        print("1. Pertenencia")
        print("2. Unión")
        print("3. Intersección")
        print("4. Complemento")
        print("5. Diferencia absoluta")
        print("6. Diferencia simetrica")
        print("7. Volver")
        print("8. Salir")

        opcion = input("Elija una opción (1-8): ")

        if opcion == "1":       # Pertenencia
            lista_a, lista_b = cargar_listas()
            pertenencia(lista_a, lista_b)
        elif opcion == "2":     # Unión
            lista_a, lista_b = cargar_listas()
            union(lista_a, lista_b)
        elif opcion == "3":     # Intersección
            lista_a, lista_b = cargar_listas()
            interseccion(lista_a, lista_b)
        elif opcion == "4":     # Complemento
            lista_a, lista_b = cargar_listas()
            complemento(lista_a, lista_b)
        elif opcion == "5":     # Diferencia absoluta
            lista_a, lista_b = cargar_listas()
            diferencia_absoluta(lista_a, lista_b)
        elif opcion == "6":     # Diferencia simetrica
            lista_a, lista_b = cargar_listas()
            diferencia_simetrica(lista_a, lista_b)
        elif opcion == "7":     # Volver
            menu_principal()
        elif opcion == "8":     # Salir
            print("Cerrando el programa...")
            sys.exit()
        else:
            print("Opción invalida.")

def menu_cadenas():
    while True:
        print("\n=== MENÚ CADENAS ===")
        print("1. Longitud")
        print("2. Concatenación")
        print("3. Potenciación")
        print("4. Reflexión")
        print("5. Volver")
        print("6. Salir")

        opcion = input("Elija una opción (1-6): ")

        if opcion == "1":       # Longitud
            cadena = input("Ingrese la cadena de texto a medir su longitud: ")
            longitud(cadena)
        elif opcion == "2":     # Concatenación
            cadena_a, cadena_b = cargar_cadenas()
            concatenacion(cadena_a, cadena_b)
        elif opcion == "3":  # Potenciación
            cadena = input("Ingrese la cadena de texto: ")
            entrada_n = input("Ingrese la potencia: ")

            # Validar n vacío o no numérico
            if entrada_n.strip() == "":
                n = 0
            else:
                try:
                    n = int(entrada_n)
                except ValueError:
                    print("La potencia debe ser un número entero.")
                    n = 0

            potenciacion(cadena, n)
        elif opcion == "4":     #Reflexión
            cadena = input("Ingrese la cadena de texto: ")
            reflexion_cadena(cadena)
        elif opcion == "5":
            menu_principal()
        elif opcion == "6":
            print("Cerrando el programa...")
            sys.exit()
        else:
            print("Opción invalida.")

def menu_lenguajes():
    while True:
        print("\n=== MENÚ LENGUAJES ===")
        print("1. Concatenación")
        print("2. Potencia")
        print("3. Reflexión")
        print("4. Unión")
        print("5. Resta")
        print("6. Clausula Kleene")
        print("7. Clausula positiva")
        print("8. Volver")
        print("9. Salir")

        opcion = input("Elija una opción (1-9): ")

        if opcion == "1":       # Concatenación
            lista_a, lista_b = cargar_listas()
            concatenacion_lenguajes(lista_a, lista_b)
        elif opcion == "2":  # Potencia
            cadena = input("Ingrese los elementos del lenguaje separados por coma: ").strip()
            entrada_n = input("Ingrese la potencia: ").strip()

            # Validar lenguaje vacío
            if not cadena:
                print("La potencia del lenguaje es vacía ∅")
                return

            lista = [x.strip() for x in cadena.split(",") if x.strip()]

            # Validar lista vacía
            if not lista:
                print("La potencia del lenguaje es vacía ∅")
                return

            if not entrada_n:
                print("La potencia del lenguaje es vacía ∅")
                return

            try:
                n = int(entrada_n)
            except ValueError:
                print("La potencia del lenguaje es vacía ∅")
                return

            potencia_lenguaje(lista, n)
        elif opcion == "3":     # Reflexión
            cadena = input("Ingrese una lista de cadenas de texto separados por coma: ")
            lista = [x.strip() for x in cadena.split(",")]
            reflexion_lenguaje(lista)
        elif opcion == "4":     # Unión
            lista_a, lista_b = cargar_listas()
            union_lenguajes(lista_a, lista_b)
        elif opcion == "5":     # Resta
            lista_a, lista_b = cargar_listas()
            resta_lenguajes(lista_a, lista_b)
        elif opcion == "6":     # Clausula Kleene
            cadena = input("Ingrese una lista de cadenas de texto separados por coma: ")
            lista = [x.strip() for x in cadena.split(",")]
            entrada_m = input("Ingrese la potencia: ").strip()

            if not entrada_m:
                print("La cláusula kleene es vacía ∅")
            else:
                try:
                    m = int(entrada_m)
                    clausula_kleene(lista, m)   # o clausula_positiva
                except ValueError:
                    print("La cláusula kleene es vacía ∅")
        elif opcion == "7":     # Clausula positiva
            cadena = input("Ingrese una lista de cadenas de texto separados por coma: ")
            lista = [x.strip() for x in cadena.split(",")]
            entrada_m = input("Ingrese la potencia: ").strip()

            if not entrada_m:
                print("La cláusula positiva es vacía ∅")
            else:
                try:
                    m = int(entrada_m)
                    clausula_kleene(lista, m)   # o clausula_positiva
                except ValueError:
                    print("La cláusula positiva es vacía ∅")
        elif opcion == "8":
            menu_principal()
        elif opcion == "9":
            print("Cerrando el programa...")
            sys.exit()
        else:
            print("Opción invalida.")

def cargar_listas():
    cadena_a = input("A (Escriba elementos separados con coma): ")
    lista_a = [x.strip() for x in cadena_a.split(",")]
    print("Lista 'A' resultante:", lista_a)
    
    cadena_b = input("B (Escriba elementos separados con coma): ")
    lista_b = [x.strip() for x in cadena_b.split(",")]
    print("Lista 'B' resultante:", lista_b)

    return lista_a, lista_b

def cargar_cadenas():
    cadena_a = input("A (Ingrese una cadena de texto): ")
    print("Lista 'A' resultante:", cadena_a)
    
    cadena_b = input("B (Ingrese una cadena de texto): ")
    print("Lista 'B' resultante:", cadena_b)

    return cadena_a, cadena_b

def pertenencia(cadena_a, cadena_b):
    if cadena_a == [''] and cadena_b == ['']:
        print("Ambas cadenas están vacías. Pertenencia vacía ∅")
        return
    
    set_a = set(cadena_a)
    set_b = set(cadena_b)

    comunes = set_b & set_a  # elementos de B que están en A

    if not comunes:
        print("Los elementos de B que pertenecen a A es: ∅")
    else:
        lista_ordenada = sorted(comunes)
        print("Los elementos de B que pertenecen a A son: ", lista_ordenada)

def union(cadena_a, cadena_b):
    set_a = set(cadena_a)
    set_b = set(cadena_b)

    # Unión
    union = set_a | set_b
    lista_ordenada = sorted(union)
    print("Unión 'A ∪ B': ", lista_ordenada)

def interseccion(cadena_a, cadena_b):
    set_a = set(cadena_a)
    set_b = set(cadena_b)

    interseccion = set_a & set_b
    elementos = ",".join(interseccion)

    if not elementos:
        print("La intersección (A ∩ B) es vacía ∅")
    else:
        lista_ordenada = sorted(elementos)
        print("La intersección (A ∩ B) es: ", lista_ordenada)

def complemento(cadena_a, cadena_b):
    set_a = set(cadena_a)
    set_b = set(cadena_b)

    complemento = (set_b - set_a)
    elementos = ", ".join(complemento)

    if not elementos:
        print("El complemento de A es vació ∅")
    else:
        lista_ordenada = sorted(elementos)
        print("El complemento de A es: ", lista_ordenada)

def diferencia_absoluta(cadena_a, cadena_b):
    set_a = set(cadena_a)
    set_b = set(cadena_b)

    dif_abs = (set_a - set_b)

    if dif_abs:
        print("La diferencia absoluta (A - B) es: ", sorted(dif_abs))
    else:
        print("La diferencia absoluta (A - B) es vacía ∅")

def diferencia_simetrica(cadena_a, cadena_b):
    set_a = set(cadena_a)
    set_b = set(cadena_b)

    dif_sim = set_a ^ set_b

    if dif_sim:
        print("La diferencia simetrica (A Δ B) es: ", sorted(dif_sim))
    else:
        print("La diferencia simetrica (A Δ B) es vacía ∅")

def longitud(cadena):
    longitud = len(cadena)
    print("La longitud de la cadena de texto es de: ", longitud," caracteres")

def concatenacion(cadena_a, cadena_b):
    resultado = cadena_a + cadena_b
    if resultado == '':
        resultado = 'vacía ∅'
    print("La concatenación es: ", resultado)

def potenciacion(cadena, n):
    resultado = cadena * n
    if resultado == '':
        resultado = 'vacía ∅'
    print(f"La cadena '{cadena}' elevada a la potencia {n} es: {resultado}")

def reflexion_cadena(cadena):
    resultado = cadena[::-1]
    if resultado == '':
        resultado = 'vacía ∅'
    print(f"La reflexión de la cadena '{cadena}' es: {resultado}")

# Concatenación de lenguajes
def concatenacion_lenguajes(lista_a, lista_b):
    resultado = []
    for x in lista_a:
        for y in lista_b:
            palabra = x + y
            resultado.append(palabra)
    print("La concatenación de lenguajes (A · B) es:", resultado)

# Potencia de un lenguaje
def potencia_lenguaje(lista, n):
    if n == 0:
        print("La potencia 0 del lenguaje es: ['ε']")
        return
    
    resultado = lista[:]   # Copiamos el lenguaje original
    
    for i in range(n-1):  # repetir n-1 veces
        nuevo = []
        for x in resultado:
            for y in lista:
                palabra = x + y
                nuevo.append(palabra)
        resultado = nuevo
    print("La potencia", n, "del lenguaje es:", resultado)

# Reflexión de un lenguaje
def reflexion_lenguaje(lista):
    resultado = []
    for palabra in lista:              # recorrer cada palabra de la lista
        invertida = ""
        for i in range(len(palabra)-1, -1, -1):  # recorrer la palabra al revés
            invertida = invertida + palabra[i]
        resultado.append(invertida)
    print("La reflexión del lenguaje es:", resultado)

# Unión de lenguajes
def union_lenguajes(lista_a, lista_b):
    resultado = []
    for x in lista_a:
        if x not in resultado:
            resultado.append(x)
    for y in lista_b:
        if y not in resultado:
            resultado.append(y)
    print("La unión de lenguajes (A ∪ B) es:", resultado)

# Resta de lenguajes
def resta_lenguajes(lista_a, lista_b):
    resultado = ['']
    for x in lista_a:
        if x not in lista_b:
            resultado.append(x)
    print("La resta de lenguajes (A - B) es:", resultado)

# Clausula de Kleene
def clausula_kleene(lista, m=3):
    # Normalizar lenguaje vacío
    if not lista or lista == [""]:
        print("Cláusula de Kleene: {'ε'}")
        return

    # Validar m
    try:
        m = int(m)
    except (ValueError, TypeError):
        print("Cláusula de Kleene: {'ε'}")
        return

    if m <= 0:
        print("Cláusula de Kleene: {'ε'}")
        return

    resultado = set()
    resultado.add("ε")  # L⁰

    for longitud in range(1, m + 1):
        combinaciones = lista[:]
        for _ in range(1, longitud):
            combinaciones = [x + y for x in combinaciones for y in lista]
        resultado.update(combinaciones)

    print(f"Cláusula de Kleene (hasta potencia {m}):", resultado)

# Clausula positiva
def clausula_positiva(lista, m=3):
    # Normalizar lenguaje vacío
    if not lista or lista == [""]:
        print("Cláusula positiva: ∅")
        return

    # Validar m
    try:
        m = int(m)
    except (ValueError, TypeError):
        print("Cláusula positiva: ∅")
        return

    if m <= 0:
        print("Cláusula positiva: ∅")
        return

    resultado = set()

    for longitud in range(1, m + 1):
        combinaciones = lista[:]
        for _ in range(1, longitud):
            combinaciones = [x + y for x in combinaciones for y in lista]
        resultado.update(combinaciones)

    print(f"Cláusula positiva (hasta potencia {m}):", resultado)

menu_principal()
