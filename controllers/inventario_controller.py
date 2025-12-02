from flask import Blueprint, render_template, request, redirect, url_for
from database import db
from models.inventario_model import Inventario
from models.producto_model import Producto
from models.sucursal_model import Sucursal

inventario_bp = Blueprint('inventario', __name__, url_prefix='/inventario')

# Listar inventario
@inventario_bp.route('/')
def listar_inventario():
    registros = Inventario.query.all()
    return render_template('inventario/index.html', inventario=registros)

# Crear registro de inventario
@inventario_bp.route('/create', methods=['GET','POST'])
def create_inventario():
    if request.method == 'POST':
        nuevo = Inventario(
            id_producto=request.form['id_producto'],
            id_sucursal=request.form['id_sucursal'],
            stock_actual=request.form['stock_actual'],
            stock_minimo=request.form['stock_minimo'],
            stock_maximo=request.form['stock_maximo']
        )
        db.session.add(nuevo)
        db.session.commit()
        return redirect(url_for('inventario.listar_inventario'))
    productos = Producto.query.all()
    sucursales = Sucursal.query.all()
    return render_template('inventario/create.html', productos=productos, sucursales=sucursales)

# Editar inventario
@inventario_bp.route('/<int:id>/editar', methods=['GET','POST'])
def editar_inventario(id):
    registro = Inventario.query.get_or_404(id)
    if request.method == 'POST':
        registro.stock_actual = request.form['stock_actual']
        registro.stock_minimo = request.form['stock_minimo']
        registro.stock_maximo = request.form['stock_maximo']
        db.session.commit()
        return redirect(url_for('inventario.listar_inventario'))
    return render_template('inventario/edit.html', inventario=registro)
