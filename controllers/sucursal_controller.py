from flask import Blueprint, render_template, request, redirect, url_for
from models.sucursal_model import Sucursal

sucursal_bp = Blueprint("sucursal", __name__, url_prefix="/sucursales")

@sucursal_bp.route("/")
def index():
    sucursales = Sucursal.get_all()
    return render_template("sucursales/index.html", sucursales=sucursales)

@sucursal_bp.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        nombre = request.form["nombre"]
        direccion = request.form["direccion"]
        telefono = request.form["telefono"]

        nueva_sucursal = Sucursal(nombre, direccion, telefono)
        nueva_sucursal.save()
        return redirect(url_for("sucursal.index"))
    return render_template("sucursales/create.html")

@sucursal_bp.route("/<int:id_sucursal>")
def show(id_sucursal):
    sucursal = Sucursal.get_by_id(id_sucursal)
    return render_template("sucursales/show.html", sucursal=sucursal)
