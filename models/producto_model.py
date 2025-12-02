from database import db
from models.detalle_compra_model import DetalleCompra


class Producto(db.Model):
    __tablename__ = 'productos'

    id_producto = db.Column(db.Integer, primary_key=True)
    categoria = db.Column(db.String(50), nullable=False)
    nombre = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.Text, nullable=True)
    precio = db.Column(db.Numeric(10,2), nullable=False)

    # Relación con proveedor
    id_proveedor = db.Column(db.Integer, db.ForeignKey('proveedores.id_proveedor'))
    proveedor = db.relationship('Proveedor', back_populates='productos')

    # Relación con inventario
    inventarios = db.relationship('Inventario', back_populates='producto')

    # Relación con detalle de compra
    detalles_compra = db.relationship('DetalleCompra', back_populates='producto')

    # Relación con detalle de venta
    detalles_venta = db.relationship('DetalleVenta', back_populates='producto')

    def __init__(self, categoria, nombre, descripcion, precio, id_proveedor):
        self.categoria = categoria
        self.nombre = nombre
        self.descripcion = descripcion
        self.precio = precio
        self.id_proveedor = id_proveedor

    # Métodos CRUD
    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Producto.query.all()

    @staticmethod
    def get_by_id(id_producto):
        return Producto.query.get(id_producto)

    def update(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()

    @property
    def inventario(self):
        """Retorna el primer inventario disponible (generalmente de la sucursal principal)"""
        if self.inventarios:
            return self.inventarios[0]
        return None

    @property
    def stock(self):
        """Retorna el stock actual del primer inventario"""
        if self.inventario:
            return self.inventario.stock_actual
        return 0
