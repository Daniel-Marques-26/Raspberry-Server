from flask import Flask, render_template, redirect, request, session
from gpiozero import LED
import sqlite3
import random

app = Flask(__name__)
app.secret_key = "Hey_Verity"

led = LED(18)

lista_curiosidades = [
    "Eu gosto de pão.",
    "Sou bom a programar.",
    "Tenho um irmão e quatro primos.",
    "Tenho duas gatas."
    ]

visitas = 0

@app.route('/')
def index():
    global visitas
    curiosidade = random.choice(lista_curiosidades)
    visitas += 1
    if led.is_lit:
        led_status = "On"
    else:
        led_status = "Off"
    return render_template("index.html",
                           user=session.get("login"),
                           led_status=led_status,
                           visitas=visitas,
                           curiosidade=curiosidade)

@app.route('/login')
def login():

    if request.method == "POST":

        login = request.form["name"]
        password = request.form["password"]

        conn = sqlite3.connect("db.sqlite")
        cursor = conn.cursor()

        command = "SELECT * FROM User WHERE login = ? AND password = ?"
        data = (login, password)

        cursor.execute(command, data)
        user = cursor.fetchone()

        conn.close()

        if user:
            session["login"] = login
            return redirect("/")

        return render_template("login.html", connecting=False)

    return render_template("login.html", connecting=True)

@app.route('/led/<string:status>')
def led_page(status):

    if status == "on":
        led.on()
        return redirect('/')
    elif status == "off":
        led.off()
        return redirect('/')
    else:
        return "Error"

app.run(host="0.0.0.0", port=8081, debug="True", use_reloader=False)
