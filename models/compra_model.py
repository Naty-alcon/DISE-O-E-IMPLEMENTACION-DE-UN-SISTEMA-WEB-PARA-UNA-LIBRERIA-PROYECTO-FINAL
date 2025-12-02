from database import db
from datetime import date
from models.inventario_model import Inventario   # 👈 añadimos inventario

class Compra(db.Model):
    __tablename__ = 'compras'

    id_compra = db.Column(db.Integer, primary_key=True)
    id_proveedor = db.Column(db.Integer, db.ForeignKey('proveedores.id_proveedor'), nullable=False)
    id_sucursal = db.Column(db.Integer, db.ForeignKey('sucursales.id_sucursal'), nullable=False)
    fecha_compra = db.Column(db.Date, default=date.today, nullable=False)
    total = db.Column(db.Numeric(10,2), nullable=False)

    # Relaciones
    proveedor = db.relationship('Proveedor', back_populates='compras')
    sucursal = db.relationship('Sucursal', back_populates='compras')
    detalles = db.relationship('DetalleCompra', back_populates='compra', cascade="all, delete-orphan")

    def __init__(self, id_proveedor, id_sucursal, total, fecha_compra=None):
        self.id_proveedor = id_proveedor
        self.id_sucursal = id_sucursal
        self.total = total
        self.fecha_compra = fecha_compra or date.today()

    # Métodos CRUD
    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Compra.query.all()

    @staticmethod
    def get_by_id(id_compra):
        return Compra.query.get(id_compra)

    def update(self, **kwargs):
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()

    # 👇 Método para actualizar inventario desde la compra
    def actualizar_inventario(self):
        for detalle in self.detalles:
            inventario = Inventario.get_by_producto_sucursal(
                id_producto=detalle.id_producto,
                id_sucursal=self.id_sucursal
            )
            if inventario:
                inventario.update(stock_actual=inventario.stock_actual + detalle.cantidad)
            else:
                nuevo_inventario = Inventario(
                    id_producto=detalle.id_producto,
                    id_sucursal=self.id_sucursal,
                    stock_actual=detalle.cantidad,
                    stock_minimo=10,   # valores por defecto
                    stock_maximo=100
                )
                nuevo_inventario.save()
