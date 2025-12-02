from database import db
from datetime import datetime

class Inventario(db.Model):
    __tablename__ = 'inventarios'

    id_inventario = db.Column(db.Integer, primary_key=True)
    id_producto = db.Column(db.Integer, db.ForeignKey('productos.id_producto'))
    id_sucursal = db.Column(db.Integer, db.ForeignKey('sucursales.id_sucursal'))
    stock_actual = db.Column(db.Integer, nullable=False)
    stock_minimo = db.Column(db.Integer, nullable=False)
    stock_maximo = db.Column(db.Integer, nullable=False)
    ultima_actualizacion = db.Column(db.DateTime, default=datetime.utcnow)

    # Relaciones
    producto = db.relationship('Producto', back_populates='inventarios')
    sucursal = db.relationship('Sucursal', back_populates='inventarios')

    def __init__(self, id_producto, id_sucursal, stock_actual, stock_minimo, stock_maximo):
        self.id_producto = id_producto
        self.id_sucursal = id_sucursal
        self.stock_actual = stock_actual
        self.stock_minimo = stock_minimo
        self.stock_maximo = stock_maximo

    # Métodos CRUD
    def save(self):
        self.ultima_actualizacion = datetime.utcnow()
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Inventario.query.all()

    @staticmethod
    def get_by_id(id_inventario):
        return Inventario.query.get(id_inventario)

    @staticmethod
    def get_by_producto_sucursal(id_producto, id_sucursal):
        """Buscar inventario específico por producto y sucursal"""
        return Inventario.query.filter_by(id_producto=id_producto, id_sucursal=id_sucursal).first()

    def update(self, **kwargs):
        for key, value in kwargs.items():
            if hasattr(self, key):   # 👈 evita errores si la clave no existe
                setattr(self, key, value)
        self.ultima_actualizacion = datetime.utcnow()
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()

    def __repr__(self):
        return f"<Inventario {self.id_inventario} - Producto {self.id_producto} - Sucursal {self.id_sucursal}>"
