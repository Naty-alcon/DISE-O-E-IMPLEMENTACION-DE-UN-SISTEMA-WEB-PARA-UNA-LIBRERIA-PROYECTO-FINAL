from database import db

class Sucursal(db.Model):
    __tablename__ = 'sucursales'

    id_sucursal = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    direccion = db.Column(db.String(150), nullable=False)
    telefono = db.Column(db.String(20), nullable=True)

    # Relación con usuarios
    usuarios = db.relationship('Usuario', back_populates='sucursal')

    # Relación con inventario
    inventarios = db.relationship('Inventario', back_populates='sucursal')

    # Relación con compras
    compras = db.relationship('Compra', back_populates='sucursal')

    # Relación con ventas
    ventas = db.relationship('Venta', back_populates='sucursal')

    def __init__(self, nombre, direccion, telefono):
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono

    # Métodos CRUD
    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Sucursal.query.all()

    @staticmethod
    def get_by_id(id_sucursal):
        return Sucursal.query.get(id_sucursal)

    def update(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()
