from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.producto_model import Producto
from models.cliente_model import Cliente
from models.venta_model import Venta
from models.detalle_venta_model import DetalleVenta
from models.sucursal_model import Sucursal
from models.inventario_model import Inventario
from models.factura_model import Factura

shop_bp = Blueprint("shop", __name__, url_prefix="/tienda")


def _get_cart():
    cart = session.get('cart', {})
    # convertir claves a str para compatibilidad de sesión
    return {str(k): int(v) for k, v in cart.items()}


def _save_cart(cart):
    session['cart'] = {str(k): int(v) for k, v in cart.items()}


@shop_bp.route("/")
def catalogo_publico():
    productos = Producto.get_all()
    return render_template("shop/index.html", productos=productos)


@shop_bp.route("/carrito", methods=["GET"]) 
def ver_carrito():
    cart = _get_cart()
    items = []
    total = 0.0
    if cart:
        productos = {str(p.id_producto): p for p in Producto.get_all()}
        for pid, qty in cart.items():
            p = productos.get(str(pid))
            if not p:
                continue
            precio = float(p.precio)
            subtotal = precio * qty
            total += subtotal
            items.append({
                'id_producto': p.id_producto,
                'nombre': p.nombre,
                'precio': precio,
                'cantidad': qty,
                'subtotal': subtotal
            })
    return render_template("shop/cart.html", items=items, total=total)


@shop_bp.route("/carrito/agregar", methods=["POST"]) 
def agregar_carrito():
    pid = request.form.get('id_producto')
    cantidad = int(request.form.get('cantidad', 1))
    if not pid:
        return redirect(url_for('shop.catalogo_publico'))
    cart = _get_cart()
    cart[pid] = cart.get(pid, 0) + max(1, cantidad)
    _save_cart(cart)
    flash('Producto añadido al carrito', 'success')
    return redirect(url_for('shop.ver_carrito'))


@shop_bp.route("/carrito/eliminar", methods=["POST"]) 
def eliminar_item():
    pid = request.form.get('id_producto')
    cart = _get_cart()
    if pid in cart:
        cart.pop(pid)
        _save_cart(cart)
    return redirect(url_for('shop.ver_carrito'))


@shop_bp.route("/checkout", methods=["POST"]) 
def checkout():
    # Datos de cliente
    tipo = request.form.get('tipo', 'persona')
    nombres = request.form.get('nombres', '').strip() or 'Cliente'
    apellidos = request.form.get('apellidos', '').strip() or 'Online'
    nit = request.form.get('nit')
    direccion = request.form.get('direccion')
    celular = request.form.get('celular')
    correo = request.form.get('correo')

    # Crear cliente rápido (sin validación compleja para MVP)
    cliente = Cliente(tipo, nombres, apellidos, nit, direccion, celular, correo)
    cliente.save()

    # Determinar sucursal destino (usar la primera disponible)
    sucursales = Sucursal.get_all()
    if not sucursales:
        flash('No hay sucursales configuradas', 'danger')
        return redirect(url_for('shop.ver_carrito'))
    id_sucursal = sucursales[0].id_sucursal

    # Construir venta
    cart = _get_cart()
    if not cart:
        flash('El carrito está vacío', 'warning')
        return redirect(url_for('shop.catalogo_publico'))

    total = 0.0
    # Asociar al usuario logueado si es cliente
    id_usuario = session.get('usuario_id') if session.get('rol') == 'cliente' else None
    nueva_venta = Venta(
        id_cliente=cliente.id_cliente,
        id_sucursal=id_sucursal,
        id_usuario=id_usuario,
        total=0.0,
        tipo_factura='electronica',
        tipo_venta='menor'
    )
    nueva_venta.save()

    # Agregar detalles
    productos = {str(p.id_producto): p for p in Producto.get_all()}
    for pid, qty in cart.items():
        p = productos.get(str(pid))
        if not p:
            continue
        precio = float(p.precio)
        detalle = DetalleVenta(
            id_venta=nueva_venta.id_venta,
            id_producto=p.id_producto,
            cantidad=int(qty),
            precio_unitario=precio
        )
        detalle.save()
        total += precio * int(qty)

        # Actualizar inventario si existe registro
        inv = Inventario.get_by_producto_sucursal(id_producto=p.id_producto, id_sucursal=id_sucursal)
        if inv:
            inv.update(stock_actual=inv.stock_actual - int(qty))

    # Actualizar total de la venta
    nueva_venta.update(total=total)

    # No generar factura aún: redirigir al paso de pago
    flash('Venta creada. Complete el pago para recibir la factura.', 'info')
    return redirect(url_for('shop.pago', id_venta=nueva_venta.id_venta))


@shop_bp.route('/pago/<int:id_venta>', methods=['GET'])
def pago(id_venta):
    venta = Venta.get_by_id(id_venta)
    if not venta:
        flash('Venta no encontrada', 'danger')
        return redirect(url_for('shop.catalogo_publico'))

    # Datos para transferencia (simulados)
    account_info = {
        'banco': 'Banco Ejemplo',
        'titular': 'Rincón del Estudiante',
        'iban': 'BO00 0000 0000 0000 0000',
        'monto': float(venta.total)
    }
    # Generar URL de QR público (usa servicio externo para simplificar)
    data = f"TRANSFER {account_info['banco']} {account_info['titular']} IBAN:{account_info['iban']} Monto:{account_info['monto']:.2f}"
    qr_url = f"https://api.qrserver.com/v1/create-qr-code/?data={data}&size=300x300"

    return render_template('shop/payment.html', venta=venta, account=account_info, qr_url=qr_url)


@shop_bp.route('/pago/confirmar', methods=['POST'])
def confirmar_pago():
    id_venta = request.form.get('id_venta')
    metodo = request.form.get('metodo')
    referencia = request.form.get('referencia')
    if not id_venta:
        flash('ID de venta inválido', 'danger')
        return redirect(url_for('shop.catalogo_publico'))

    venta = Venta.get_by_id(int(id_venta))
    if not venta:
        flash('Venta no encontrada', 'danger')
        return redirect(url_for('shop.catalogo_publico'))

    # Marcar como pagado (en un sistema real validar confirmación externa)
    venta.update(estado_pago='pagado', metodo_pago=metodo, referencia_pago=referencia, pagado=True)

    # Generar factura ahora que está pagado
    numero_factura = f"FAC-ONLINE-{venta.id_venta}"
    factura = Factura.crear_desde_venta(venta, numero_factura)

    # Limpiar carrito
    session.pop('cart', None)

    flash('Pago confirmado. Factura generada.', 'success')
    return redirect(url_for('factura.ver_factura', id_factura=factura.id_factura))
