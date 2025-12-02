from flask import Blueprint, render_template, request, redirect, url_for
from models.producto_model import Producto
from models.proveedor_model import Proveedor

producto_bp = Blueprint("producto", __name__, url_prefix="/productos")

@producto_bp.route("/")
def index():
    productos = Producto.get_all()
    return render_template("productos/index.html", productos=productos)

@producto_bp.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        categoria = request.form["categoria"]
        nombre = request.form["nombre"]
        descripcion = request.form["descripcion"]
        precio = request.form["precio"]
        id_proveedor = request.form["id_proveedor"]

        nuevo_producto = Producto(categoria, nombre, descripcion, precio, id_proveedor)
        nuevo_producto.save()
        return redirect(url_for("producto.index"))

    proveedores = Proveedor.get_all()
    return render_template("productos/create.html", proveedores=proveedores)

@producto_bp.route("/<int:id_producto>")
def show(id_producto):
    producto = Producto.get_by_id(id_producto)
    return render_template("productos/show.html", producto=producto)
