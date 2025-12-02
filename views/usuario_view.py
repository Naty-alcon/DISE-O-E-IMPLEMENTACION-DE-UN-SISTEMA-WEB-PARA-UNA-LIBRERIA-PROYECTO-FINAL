from flask import render_template

def list(usuarios):
    return render_template("usuarios/index.html", usuarios=usuarios)

def create():
    return render_template("usuarios/create.html")

def login(error=None):
    return render_template("usuarios/login.html", error=error)
