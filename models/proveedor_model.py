from database import db

class Proveedor(db.Model):
    __tablename__ = 'proveedores'

    id_proveedor = db.Column(db.Integer, primary_key=True)
    tipo = db.Column(db.String(50), nullable=False)       # editorial, distribuidor, etc.
    nombre = db.Column(db.String(100), nullable=False)
    direccion = db.Column(db.String(150), nullable=True)
    celular = db.Column(db.String(20), nullable=True)
    email = db.Column(db.String(100), nullable=True)

    # Relación con productos
    productos = db.relationship('Producto', back_populates='proveedor')

    # Relación con compras
    compras = db.relationship('Compra', back_populates='proveedor')

    def __init__(self, tipo, nombre, direccion, celular, email):
        self.tipo = tipo
        self.nombre = nombre
        self.direccion = direccion
        self.celular = celular
        self.email = email

    # Métodos CRUD
    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Proveedor.query.all()

    @staticmethod
    def get_by_id(id_proveedor):
        return Proveedor.query.get(id_proveedor)

    def update(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()
