import socket
import random
import threading
import json

HOST = "127.0.0.1"
PORT = 5001

TAMANO = 15


def crear_tablero():

    return [
        [" " for _ in range(TAMANO)]
        for _ in range(TAMANO)
    ]


def obtener_palabras():

    with open(
        "palabras.txt",
        "r",
        encoding="utf-8"
    ) as archivo:

        palabras = archivo.read().splitlines()

    return random.sample(
        palabras,
        5
    )


def colocar_horizontal(
        tablero,
        palabra,
        posiciones
):

    intentos = 0

    while intentos < 100:
        fila = random.randint(
            0,
            TAMANO - 1
        )

        columna = random.randint(
            0,
            TAMANO - len(palabra)
        )

        valido = True

        for i in range(len(palabra)):
            letra_actual = tablero[fila][columna+i]
            if (
                letra_actual != " "
                and letra_actual != palabra[i]
            ):
                valido = False
                break

        if valido:

            coords = []

            for i, letra in enumerate(palabra):
                tablero[fila][columna+i] = letra
                coords.append(
                    [fila, columna+i]
                )

            posiciones[palabra] = coords

            return

        intentos += 1


def colocar_vertical(
        tablero,
        palabra,
        posiciones
):

    intentos = 0

    while intentos < 100:
        fila = random.randint(
            0,
            TAMANO - len(palabra)
        )

        columna = random.randint(
            0,
            TAMANO - 1
        )

        valido = True

        for i in range(len(palabra)):
            letra_actual = tablero[fila+i][columna]
            if (
                letra_actual != " "
                and letra_actual != palabra[i]
            ):
                valido = False
                break

        if valido:
            coords = []
            for i, letra in enumerate(palabra):
                tablero[fila+i][columna] = letra
                coords.append(
                    [fila+i, columna]
                )
            posiciones[palabra] = coords
            return
        intentos += 1


def colocar_palabra(
        tablero,
        palabra,
        posiciones
):

    direccion = random.choice(
        ["horizontal", "vertical"]
    )

    if direccion == "horizontal":

        colocar_horizontal(
            tablero,
            palabra,
            posiciones
        )

    else:

        colocar_vertical(
            tablero,
            palabra,
            posiciones
        )


def llenar_vacios(tablero):

    for fila in range(TAMANO):

        for col in range(TAMANO):

            if tablero[fila][col] == " ":

                tablero[fila][col] = random.choice(
                    "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
                )


def generar_juego():
    tablero = crear_tablero()
    palabras = obtener_palabras()
    posiciones = {}
    hilos = []

    for palabra in palabras:
        hilo = threading.Thread(
            target=colocar_palabra,
            args=(
                tablero,
                palabra,
                posiciones
            )
        )

        hilo.start()

        hilos.append(hilo)

    for hilo in hilos:
        hilo.join()

    llenar_vacios(
        tablero
    )

    return {
        "tablero": tablero,
        "palabras": palabras,
        "posiciones": posiciones
    }


servidor = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

servidor.bind(
    (HOST, PORT)
)

servidor.listen()

print(
    "Servidor iniciado en puerto 5001"
)

while True:

    cliente, direccion = servidor.accept()

    try:

        mensaje = cliente.recv(
            1024
        ).decode()

        if mensaje == "INICIAR":

            juego = generar_juego()

            respuesta = json.dumps(
                juego
            )

            cliente.sendall(
                respuesta.encode()
            )

    except Exception as e:

        print(
            "Error:",
            e
        )

    finally:

        cliente.close()