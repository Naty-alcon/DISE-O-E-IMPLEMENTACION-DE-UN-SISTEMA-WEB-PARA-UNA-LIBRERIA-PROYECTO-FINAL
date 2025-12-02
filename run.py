from flask import Flask, request, render_template, redirect, url_for
from database import db
from controllers.usuario_controller import usuario_bp
from controllers.cliente_controller import cliente_bp
from controllers.producto_controller import producto_bp
from controllers.proveedor_controller import proveedor_bp
from controllers.sucursal_controller import sucursal_bp
from controllers.inventario_controller import inventario_bp
from controllers.compra_controller import compra_bp
from controllers.venta_controller import venta_bp
from controllers.factura_controller import factura_bp
from controllers.shop_controller import shop_bp

app = Flask(__name__)
app.secret_key = "super_secret_key"  # 🔒 Cambiar por una clave segura en producción

# Configuración de la base de datos
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///rincon_estudiante.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

# Registro de Blueprints
app.register_blueprint(usuario_bp)
app.register_blueprint(cliente_bp)
app.register_blueprint(producto_bp)
app.register_blueprint(proveedor_bp)
app.register_blueprint(sucursal_bp)
app.register_blueprint(inventario_bp)
app.register_blueprint(compra_bp)
app.register_blueprint(venta_bp)
app.register_blueprint(factura_bp)
app.register_blueprint(shop_bp)


# Helper para marcar la sección activa en el navbar
@app.context_processor
def utility_processor():
    def is_active(path):
        return "active" if request.path.startswith(path) else ""
    return dict(is_active=is_active)

# Crear tablas si no existen
with app.app_context():
    db.create_all()

from models.producto_model import Producto

@app.route("/")
def landing():
    return render_template("landing.html")

@app.route("/catalogo")
def catalogo():
    productos = Producto.get_all()
    return render_template("inicio.html", productos=productos)

@app.route("/inicio")
def inicio():
    return redirect(url_for("landing"))



if __name__ == "__main__":
    app.run(debug=True)
