from database import db
from datetime import datetime

class Venta(db.Model):
    __tablename__ = 'ventas'

    id_venta = db.Column(db.Integer, primary_key=True)
    id_cliente = db.Column(db.Integer, db.ForeignKey('clientes.id_cliente'))
    id_sucursal = db.Column(db.Integer, db.ForeignKey('sucursales.id_sucursal'))
    id_usuario = db.Column(db.Integer, db.ForeignKey('usuarios.id_usuario'))
    fecha_venta = db.Column(db.DateTime, default=datetime.utcnow)
    total = db.Column(db.Numeric(10,2), nullable=False)
    tipo_factura = db.Column(db.String(20), nullable=False)   # electrónica / impresa
    tipo_venta = db.Column(db.String(20), nullable=False)     # mayor / menor
    # Estado de pago: 'pendiente', 'pagado', 'cancelado'
    estado_pago = db.Column(db.String(20), default='pendiente')
    metodo_pago = db.Column(db.String(50), nullable=True)
    referencia_pago = db.Column(db.String(100), nullable=True)
    pagado = db.Column(db.Boolean, default=False)

    # Relaciones
    cliente = db.relationship('Cliente', back_populates='ventas')
    sucursal = db.relationship('Sucursal', back_populates='ventas')
    usuario = db.relationship('Usuario', back_populates='ventas')
    detalles = db.relationship('DetalleVenta', back_populates='venta')
    factura = db.relationship('Factura', back_populates='venta', uselist=False)

    def __init__(self, id_cliente, id_sucursal, id_usuario, total, tipo_factura, tipo_venta,
                 estado_pago='pendiente', metodo_pago=None, referencia_pago=None, pagado=False):
        self.id_cliente = id_cliente
        self.id_sucursal = id_sucursal
        self.id_usuario = id_usuario
        self.total = total
        self.tipo_factura = tipo_factura
        self.tipo_venta = tipo_venta
        self.estado_pago = estado_pago
        self.metodo_pago = metodo_pago
        self.referencia_pago = referencia_pago
        self.pagado = pagado

    # Métodos CRUD
    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Venta.query.all()

    @staticmethod
    def get_by_id(id_venta):
        return Venta.query.get(id_venta)

    def update(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()
