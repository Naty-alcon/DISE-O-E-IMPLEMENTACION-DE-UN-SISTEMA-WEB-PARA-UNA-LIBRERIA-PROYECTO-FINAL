from flask import Blueprint, render_template, request, redirect, url_for
from models.compra_model import Compra
from models.proveedor_model import Proveedor
from models.sucursal_model import Sucursal
from models.producto_model import Producto
from database import db
from datetime import datetime

# ✔ Corrección: url_prefix y sin la "x"
compra_bp = Blueprint("compra", __name__, url_prefix="/compras")

# 👉 Listar compras
@compra_bp.route("/")
def index():
    compras = Compra.get_all()
    return render_template("inventario/compras/index.html", compras=compras)

# 👉 Ver detalles de una compra
@compra_bp.route("/<int:id_compra>")
def show(id_compra):
    compra = Compra.get_by_id(id_compra)
    return render_template("inventario/compras/show.html", compra=compra)

# 👉 Crear nueva compra
@compra_bp.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        id_proveedor = request.form["id_proveedor"]
        id_sucursal = request.form["id_sucursal"]

        # convertir fecha del formulario (string → date)
        fecha_compra = datetime.strptime(request.form["fecha_compra"], "%Y-%m-%d").date()

        total = float(request.form["total_compra"])

        # Crear la compra
        nueva_compra = Compra(
            id_proveedor=id_proveedor,
            id_sucursal=id_sucursal,
            fecha_compra=fecha_compra,
            total=total
        )
        nueva_compra.save()

        return redirect(url_for("compra.index"))

    proveedores = Proveedor.get_all()
    sucursales = Sucursal.get_all()
    productos = Producto.get_all()
    return render_template("inventario/compras/create.html", proveedores=proveedores, sucursales=sucursales, productos=productos)
