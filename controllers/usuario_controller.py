from flask import Blueprint, render_template, request, redirect, url_for, session
from models.usuario_model import Usuario
from database import db

usuario_bp = Blueprint("usuario", __name__, url_prefix="/usuarios")

# 👉 Ruta para listar usuarios (solo administrador)
@usuario_bp.route("/")
def index():
    if "usuario_id" not in session or session.get("rol") != "administrador":
        return redirect(url_for("usuario.login"))
    usuarios = Usuario.get_all()
    return render_template("usuarios/index.html", usuarios=usuarios)

# 👉 Ruta para crear usuario (solo administrador)
@usuario_bp.route("/create", methods=["GET", "POST"])
def create():
    if "usuario_id" not in session or session.get("rol") != "administrador":
        return redirect(url_for("usuario.login"))

    if request.method == "POST":
        nombre = request.form.get("nombre")
        apellido = request.form.get("apellido")
        usuario = request.form.get("usuario")
        password = request.form.get("password")
        rol = request.form.get("rol")
        email = request.form.get("email")
        celular = request.form.get("celular")
        id_sucursal = request.form.get("id_sucursal")

        # Validación básica
        if not nombre or not usuario or not password or not rol:
            return render_template("usuarios/create.html", error="Faltan campos obligatorios")

        nuevo_usuario = Usuario(nombre, apellido, usuario, password, rol, email, celular, id_sucursal)
        nuevo_usuario.save()
        return redirect(url_for("usuario.index"))

    return render_template("usuarios/create.html")

# 👉 Ruta para login
@usuario_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form.get("usuario")
        password = request.form.get("password")

        usuario = Usuario.query.filter_by(usuario=user, estado="activo").first()
        if usuario and usuario.check_password(password):
            session["usuario_id"] = usuario.id_usuario
            session["rol"] = usuario.rol
            session["nombre"] = usuario.nombre

            # Redirección según rol
            if usuario.rol == "administrador":
                return redirect(url_for("usuario.index"))
            elif usuario.rol == "vendedor":
                return redirect(url_for("venta.index"))
            elif usuario.rol == "cliente":
                return redirect(url_for("shop.catalogo_publico"))
            else:
                return redirect(url_for("landing"))
        else:
            return render_template("usuarios/login.html", error="Credenciales inválidas")

    return render_template("usuarios/login.html")

# 👉 Ruta para logout
@usuario_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("landing"))

@usuario_bp.route("/edit/<int:id_usuario>", methods=["GET", "POST"])
def edit(id_usuario):
    usuario = Usuario.get_by_id(id_usuario)
    if not usuario:
        return redirect(url_for("usuario.index"))

    if request.method == "POST":
        usuario.nombre = request.form["nombre"]
        usuario.apellido = request.form["apellido"]
        usuario.usuario = request.form["usuario"]
        usuario.email = request.form["email"]
        usuario.celular = request.form["celular"]
        usuario.rol = request.form["rol"]
        usuario.id_sucursal = request.form["id_sucursal"]
        usuario.update()
        return redirect(url_for("usuario.index"))
     
# 👉 Ruta para eliminar usuario
    return render_template("usuarios/edit.html", usuario=usuario)
@usuario_bp.route("/delete/<int:id_usuario>", methods=["POST"])
def delete(id_usuario):
    if "usuario_id" not in session or session.get("rol") != "administrador":
        return redirect(url_for("usuario.login"))
    
    usuario = Usuario.get_by_id(id_usuario)
    if not usuario:
        return redirect(url_for("usuario.index"))
    
    usuario.delete()
    return redirect(url_for("usuario.index"))
 