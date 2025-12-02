from flask import Blueprint, render_template, redirect, url_for
from models.factura_model import Factura

factura_bp = Blueprint("factura", __name__, url_prefix="/facturas")

# 👉 Ver factura generada
@factura_bp.route("/<int:id_factura>")
def ver_factura(id_factura):
    factura = Factura.get_by_id(id_factura)
    if not factura:
        return "Factura no encontrada", 404
    # Obtener los detalles de la venta asociada
    venta = factura.venta if factura else None
    detalles = venta.detalles if venta else []
    return render_template("facturas/show.html", factura=factura, detalles=detalles)

# 👉 Listar todas las facturas
@factura_bp.route("/")
def index():
    facturas = Factura.get_all()
    return render_template("facturas/index.html", facturas=facturas)

# 👉 Anular factura
@factura_bp.route("/anular/<int:id_factura>")
def anular(id_factura):
    factura = Factura.get_by_id(id_factura)
    if factura:
        factura.update(estado="anulada")
    return redirect(url_for("factura.index"))

