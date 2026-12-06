import random
import time

def generar_arbol():
    # constantes de tamaño
    ALTURA = 10
    ANCHO_TRONCO = 3
    ALTO_TRONCO = 2
    ancho_max = 2 * ALTURA - 1

    adornos = ['o', '@', '+']

    colores = {
        "verde": "\033[92m",
        "rojo": "\033[91m",
        "amarillo": "\033[93m",
        "azul": "\033[94m",
        "marron": "\033[38;2;92;51;23m",
        "reset": "\033[0m"
    }

    colores_luces = ["rojo", "amarillo", "azul"]

    # colores de los elementos fijos: estrella y hojas
    hoja = colores["verde"] + "*" + colores["reset"]
    estrella = colores["amarillo"] + "★" + colores["reset"]
    tronco = colores["marron"] + "|||" + colores["reset"]

    # DISEÑAR ÁRBOL
    # escribir estrella
    for i in range(0, ALTURA - 1):
        print(" ", end="")
        time.sleep(0.1)
    print(estrella)

    # escribir copa
    j = 0  # contador hasta 2 * i + 1
    for i in range(0, ALTURA):
        espacios = " " * (ALTURA - 1 - i)
        print(espacios, end="")
        time.sleep(0.1)

        while j < 2 * i + 1:

            # elegir adorno u hoja
            if random.random() > 0.45:
                posicion = random.randint(0, len(adornos) - 1)
                caracter = adornos[posicion]
                nombre_color = random.choice(colores_luces)
                adorno_coloreado = colores[nombre_color] + caracter + colores["reset"]
                caracter = adorno_coloreado
            else:
                caracter = hoja
            print(caracter, end="")
            j += 1
            time.sleep(0.1)
        print()
        j = 0

    # escribir tronco
    for i in range(0, ALTO_TRONCO):
        espacios_totales = (ancho_max - ANCHO_TRONCO) // 2
        espacios = " " * espacios_totales
        print(espacios + tronco)
        time.sleep(0.2)

def abrir_archivo():

    carta = open("carta.txt", "r", encoding="utf-8").read()

    print("\n¡FELIZ NAVIDAD, AMOOOR! <3\n")

    for caracter in carta:
        print(caracter, end="")
        time.sleep(0.0001)

def encabezado_carta():

    print()

    colores = {
        "morado_claro": "\033[38;2;200;162;255m",
        "naranja_claro": "\033[38;2;255;179;102m",
        "reset": "\033[0m"
    }

    puntos = colores["morado_claro"] + "." + colores["reset"]
    guiones = colores["naranja_claro"] + "-" + colores["reset"]
    cadena = ".-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-.-"

    for c in cadena:
        if c == ".":
            print(puntos, end="")
        else:
            print(guiones, end="")

    print()

generar_arbol()
encabezado_carta()
abrir_archivo()
encabezado_carta()

