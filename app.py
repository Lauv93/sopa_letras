from flask import Flask, render_template
import socket
import json

app = Flask(__name__)

HOST = "127.0.0.1"
PORT = 5001


@app.route("/")
def inicio():

    try:

        cliente = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        cliente.connect(
            (HOST, PORT)
        )

        print("Conectado al servidor")

        cliente.send(
            "INICIAR".encode()
        )

        print("Solicitud enviada")

        datos = cliente.recv(50000)

        print("Datos recibidos")

        cliente.close()

        juego = json.loads(
            datos.decode()
        )

        print("JSON cargado")

        return render_template(
            "index.html",
            tablero=juego["tablero"],
            palabras=juego["palabras"],
            posiciones=juego["posiciones"]
        )

    except Exception as e:

        return f"""
        <h2>Error</h2>
        <pre>{str(e)}</pre>
        """


if __name__ == "__main__":
    app.run(
        debug=True
    )