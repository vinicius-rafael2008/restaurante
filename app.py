
from flask import Flask, render_template, request, redirect, url_for, flash
import database as db

app = Flask(__name__)
app.secret_key = "restaurante_sabor_brasa_key"


# --- PÁGINA INICIAL ---

@app.route("/")
def index():

    categoria = request.args.get("categoria", "").strip()
    termo = request.args.get("q", "").strip()

    pratos = db.listar_cardapio(
        categoria=categoria or None,
        termo=termo or None
    )

    return render_template(
        "index.html",
        pratos=pratos,
        categoria_ativa=categoria,
        termo=termo
    )


# --- CADASTRO DE PRATOS ---

@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():

    if request.method == "POST":

        nome = request.form.get("nome", "").strip()
        categoria = request.form.get("categoria", "").strip()
        descricao = request.form.get("descricao", "").strip()
        imagem_url = request.form.get("imagem_url", "").strip()

        try:
            preco = float(
                request.form.get("preco", "").replace(",", ".")
            )
        except ValueError:
            flash("Informe um preço válido.", "erro")
            return render_template("cadastro.html")

        if not nome or not categoria or not descricao:
            flash("Preencha todos os campos obrigatórios.", "erro")
            return render_template("cadastro.html")

        if preco <= 0:
            flash("O preço deve ser maior que zero.", "erro")
            return render_template("cadastro.html")

        db.inserir_prato(
            nome,
            categoria,
            descricao,
            preco,
            imagem_url
        )

        flash(f"Prato '{nome}' adicionado ao cardápio!", "sucesso")

        return redirect(url_for("index"))

    return render_template("cadastro.html")


# --- EDITAR PRATOS ---

@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):

    prato = db.buscar_prato_id(id)

    if not prato:
        flash("Prato não encontrado.", "erro")
        return redirect(url_for("index"))

    if request.method == "POST":

        nome = request.form.get("nome", "").strip()
        categoria = request.form.get("categoria", "").strip()
        descricao = request.form.get("descricao", "").strip()
        imagem_url = request.form.get("imagem_url", "").strip()

        

from flask import Flask, render_template, request, redirect, url_for, flash
import database as db

app = Flask(__name__)
app.secret_key = "restaurante_sabor_brasa_key"


# --- PÁGINA INICIAL ---

@app.route("/")
def index():

    categoria = request.args.get("categoria", "").strip()
    termo = request.args.get("q", "").strip()

    pratos = db.listar_cardapio(
        categoria=categoria or None,
        termo=termo or None
    )

    return render_template(
        "index.html",
        pratos=pratos,
        categoria_ativa=categoria,
        termo=termo
    )


# --- CADASTRO DE PRATOS ---

@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():

    if request.method == "POST":

        nome = request.form.get("nome", "").strip()
        categoria = request.form.get("categoria", "").strip()
        descricao = request.form.get("descricao", "").strip()
        imagem_url = request.form.get("imagem_url", "").strip()

        try:
            preco = float(
                request.form.get("preco", "").replace(",", ".")
            )
        except ValueError:
            flash("Informe um preço válido.", "erro")
            return render_template("cadastro.html")

        if not nome or not categoria or not descricao:
            flash("Preencha todos os campos obrigatórios.", "erro")
            return render_template("cadastro.html")

        if preco <= 0:
            flash("O preço deve ser maior que zero.", "erro")
            return render_template("cadastro.html")

        db.inserir_prato(
            nome,
            categoria,
            descricao,
            preco,
            imagem_url
        )

        flash(f"Prato '{nome}' adicionado ao cardápio!", "sucesso")

        return redirect(url_for("index"))

    return render_template("cadastro.html")


# --- EDITAR PRATOS ---

@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):

    prato = db.buscar_prato_id(id)

    if not prato:
        flash("Prato não encontrado.", "erro")
        return redirect(url_for("index"))

    if request.method == "POST":

        nome = request.form.get("nome", "").strip()
        categoria = request.form.get("categoria", "").strip()
        descricao = request.form.get("descricao", "").strip()
        imagem_url = request.form.get("imagem_url", "").strip()

        try:
            preco = float(
                request.form.get("preco