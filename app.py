from flask import Flask, render_template, request
import random

app = Flask(__name__)

def responder(msg):
    msg = msg.lower()

    if "oi" in msg:
        return random.choice(["Oi", "E aí", "Fala"])
    
    return "Não entendi"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/responder", methods=["POST"])
def resposta():
    msg = request.form["msg"]
    return responder(msg)

app.run(debug=True)