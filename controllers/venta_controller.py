from flask import Blueprint, render_template, request, redirect, url_for, session, jsonify
from models.venta_model import Venta
from models.detalle_venta_model import DetalleVenta
from models.factura_model import Factura
from models.cliente_model import Cliente
from models.producto_model import Producto
from models.sucursal_model import Sucursal   # 👈 añadimos sucursales
from models.inventario_model import Inventario   # 👈 añadimos inventario
from database import db

venta_bp = Blueprint("venta", __name__, url_prefix="/ventas")

# 👉 Listar ventas
@venta_bp.route("/")
def index():
    ventas = Venta.get_all()
    return render_template("ventas/index.html", ventas=ventas)

# 👉 Crear nueva venta
@venta_bp.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        id_cliente = request.form["id_cliente"]
        id_sucursal = request.form["id_sucursal"]   # 👈 ahora viene de un select con nombre
        id_usuario = session.get("usuario_id")      # vendedor logueado
        tipo_factura = request.form["tipo_factura"]
        tipo_venta = request.form["tipo_venta"]
        total = 0

        # Crear la venta
        nueva_venta = Venta(id_cliente, id_sucursal, id_usuario, total, tipo_factura, tipo_venta)
        nueva_venta.save()

        # Agregar detalles de la venta
        productos = request.form.getlist("productos")
        cantidades = request.form.getlist("cantidades")
        precios = request.form.getlist("precios")

        for i in range(len(productos)):
            detalle = DetalleVenta(
                id_venta=nueva_venta.id_venta,
                id_producto=productos[i],
                cantidad=int(cantidades[i]),
                precio_unitario=float(precios[i])
            )
            detalle.save()
            total += detalle.cantidad * detalle.precio_unitario

            # 👇 Actualizar inventario
            inventario = Inventario.get_by_producto_sucursal(
                id_producto=productos[i],
                id_sucursal=id_sucursal
            )
            if inventario:
                nuevo_stock = inventario.stock_actual - detalle.cantidad
                inventario.update(stock_actual=nuevo_stock)

        # Actualizar el total de la venta
        nueva_venta.update(total=total)

        # Generar factura automáticamente
        numero_factura = f"FAC-{nueva_venta.id_venta}"
        factura = Factura.crear_desde_venta(nueva_venta, numero_factura)

        return redirect(url_for("factura.ver_factura", id_factura=factura.id_factura))

    clientes = Cliente.get_all()
    productos = Producto.get_all()
    sucursales = Sucursal.get_all()   # 👈 enviamos sucursales al template
    return render_template("ventas/create.html", clientes=clientes, productos=productos, sucursales=sucursales)

# 👉 Ver detalles de una venta
@venta_bp.route("/<int:id_venta>")
def show(id_venta):
    venta = Venta.get_by_id(id_venta)
    sucursal = Sucursal.get_by_id(venta.id_sucursal)   # 👈 obtenemos nombre de sucursal
    return render_template("ventas/show.html", venta=venta, sucursal=sucursal)

# 👉 API: Detalles de una venta en JSON
@venta_bp.route("/<int:id_venta>/detalles.json")
def detalles_json(id_venta):
    venta = Venta.get_by_id(id_venta)
    if not venta:
        return jsonify(success=False, data=[]), 404

    items = []
    for d in venta.detalles:
        items.append({
            "producto_nombre": d.producto.nombre if d.producto else "",
            "cantidad": d.cantidad,
            "precio_unitario": float(d.precio_unitario)
        })
    return jsonify(success=True, data=items)
