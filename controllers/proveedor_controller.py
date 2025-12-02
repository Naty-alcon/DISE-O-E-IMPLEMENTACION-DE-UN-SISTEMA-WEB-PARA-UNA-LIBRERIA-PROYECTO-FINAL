from flask import Blueprint, render_template, request, redirect, url_for
from models.proveedor_model import Proveedor

proveedor_bp = Blueprint("proveedor", __name__, url_prefix="/proveedores")

@proveedor_bp.route("/")
def index():
    proveedores = Proveedor.get_all()
    return render_template("proveedores/index.html", proveedores=proveedores)

@proveedor_bp.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        tipo = request.form["tipo"]
        nombre = request.form["nombre"]
        direccion = request.form["direccion"]
        celular = request.form["celular"]
        email = request.form["email"]

        nuevo_proveedor = Proveedor(tipo, nombre, direccion, celular, email)
        nuevo_proveedor.save()
        return redirect(url_for("proveedor.index"))
    return render_template("proveedores/create.html")

@proveedor_bp.route("/<int:id_proveedor>")
def show(id_proveedor):
    proveedor = Proveedor.get_by_id(id_proveedor)
    return render_template("proveedores/show.html", proveedor=proveedor)

@proveedor_bp.route("/edit/<int:id_proveedor>", methods=["GET", "POST"])
def edit(id_proveedor):
    proveedor = Proveedor.get_by_id(id_proveedor)
    if not proveedor:
        return redirect(url_for("proveedor.index"))

    if request.method == "POST":
        proveedor.nombre = request.form["nombre"]
        proveedor.nit = request.form["nit"]
        proveedor.direccion = request.form["direccion"]
        proveedor.celular = request.form["celular"]
        proveedor.correo = request.form["correo"]
        proveedor.update()
        return redirect(url_for("proveedor.show", id_proveedor=id_proveedor))

    return render_template("proveedores/edit.html", proveedor=proveedor)

@proveedor_bp.route("/delete/<int:id_proveedor>", methods=["POST"])
def delete(id_proveedor):
    proveedor = Proveedor.get_by_id(id_proveedor)
    if proveedor:
        proveedor.delete()
    return redirect(url_for("proveedor.index"))
