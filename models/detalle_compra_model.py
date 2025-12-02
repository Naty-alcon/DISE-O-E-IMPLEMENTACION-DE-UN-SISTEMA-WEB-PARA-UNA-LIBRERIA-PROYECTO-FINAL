from database import db

class DetalleCompra(db.Model):
    __tablename__ = 'detalles_compra'

    id_detalle_compra = db.Column(db.Integer, primary_key=True)
    id_compra = db.Column(db.Integer, db.ForeignKey('compras.id_compra'))
    id_producto = db.Column(db.Integer, db.ForeignKey('productos.id_producto'))
    cantidad = db.Column(db.Integer, nullable=False)
    precio_unitario = db.Column(db.Numeric(10,2), nullable=False)

    # Relaciones
    compra = db.relationship('Compra', back_populates='detalles')
    producto = db.relationship('Producto', back_populates='detalles_compra')

    def __init__(self, id_compra, id_producto, cantidad, precio_unitario):
        self.id_compra = id_compra
        self.id_producto = id_producto
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario

    # Métodos CRUD
    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return DetalleCompra.query.all()

    @staticmethod
    def get_by_id(id_detalle_compra):
        return DetalleCompra.query.get(id_detalle_compra)

    def update(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()
