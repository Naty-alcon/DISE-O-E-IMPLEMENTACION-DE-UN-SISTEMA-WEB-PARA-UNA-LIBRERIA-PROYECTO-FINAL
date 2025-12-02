from flask import Blueprint, render_template, request, redirect, url_for
from models.cliente_model import Cliente

cliente_bp = Blueprint("cliente", __name__, url_prefix="/clientes")

@cliente_bp.route("/")
def index():
    clientes = Cliente.get_all()
    return render_template("clientes/index.html", clientes=clientes)

@cliente_bp.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        tipo = request.form["tipo"]
        nombres = request.form["nombres"]
        apellidos = request.form["apellidos"]
        nit = request.form["nit"]
        direccion = request.form["direccion"]
        celular = request.form["celular"]
        correo = request.form["correo"]

        nuevo_cliente = Cliente(tipo, nombres, apellidos, nit, direccion, celular, correo)
        nuevo_cliente.save()
        return redirect(url_for("cliente.index"))
    return render_template("clientes/create.html")

@cliente_bp.route("/<int:id_cliente>")
def show(id_cliente):
    cliente = Cliente.get_by_id(id_cliente)
    return render_template("clientes/show.html", cliente=cliente)

@cliente_bp.route("/edit/<int:id_cliente>", methods=["GET", "POST"])
def edit(id_cliente):
    cliente = Cliente.get_by_id(id_cliente)
    if not cliente:
        return redirect(url_for("cliente.index"))

    if request.method == "POST":
        cliente.tipo = request.form["tipo"]
        cliente.nombres = request.form["nombres"]
        cliente.apellidos = request.form["apellidos"]
        cliente.nit = request.form["nit"]
        cliente.direccion = request.form["direccion"]
        cliente.celular = request.form["celular"]
        cliente.correo = request.form["correo"]
        cliente.update()  # método en el modelo que hace db.session.commit()
        return redirect(url_for("cliente.show", id_cliente=id_cliente))

    return render_template("clientes/edit.html", cliente=cliente)
@cliente_bp.route("/delete/<int:id_cliente>", methods=["POST"])
def delete(id_cliente):
    cliente = Cliente.get_by_id(id_cliente)
    if cliente:
        cliente.delete()
    return redirect(url_for("cliente.index"))
