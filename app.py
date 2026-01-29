import random
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return "Meu WebService"


@app.route("/mensagem")
def página_mensagem():
    return "oi"



@app.route("/index")
def poesia():
    cores = ["#FACADA",
             "#BABACA",
             "skyblue",
             "plum"

             ]
    cores_escolhida = random.choice(cores)
    return render_template("index.html", cor_html = cores_escolhida)


@app.route("/historia")
def historia():
    animais = ["pacu",
               "formiga",
               "pinguim",
               "ornitorrinco",
               "lesma"]
    
    verbos = ["correr",
              "aprender",
              "estudar",
              "construir",
              "matar"]
    
    objetos = ["cadeira",
               "mesa",
               "caderno",
               "lápis",
               "relógio"]
    
    lugares = ["escola",
               "fábrica",
               "arena",
               "ônibus",
               "casa"]
    imagens = ["static/coelho1.jpg","static/verbo1.jpg", "static/objeto02.jpg", "static/lugar01.jpg", "static/hamster01.jpg" ]

    imagem_escolhido = random.choice(imagens)
    animal_escolhido = random.choice(animais)
    verbo_escolhido = random.choice(verbos)
    objeto_escolhido = random.choice(objetos)
    lugar_escolhido = random.choice(lugares)

    return render_template("historia.html", animal_historia = animal_escolhido, verbo_historia = verbo_escolhido, objeto_historia = objeto_escolhido, lugar_historia = lugar_escolhido, imagem_historia = imagem_escolhido )






app.run(host="0.0.0.0", port=8080)