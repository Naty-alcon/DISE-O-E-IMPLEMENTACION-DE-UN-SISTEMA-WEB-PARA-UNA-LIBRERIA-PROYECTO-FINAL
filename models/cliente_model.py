from database import db

class Cliente(db.Model):
    __tablename__ = 'clientes'

    id_cliente = db.Column(db.Integer, primary_key=True)
    tipo = db.Column(db.String(50), nullable=False)   # persona natural / empresa
    nombres = db.Column(db.String(100), nullable=False)
    apellidos = db.Column(db.String(100), nullable=False)
    nit = db.Column(db.String(20), nullable=True)
    direccion = db.Column(db.String(150), nullable=True)
    celular = db.Column(db.String(20), nullable=True)
    correo = db.Column(db.String(100), nullable=True)

    # Relación con ventas
    ventas = db.relationship('Venta', back_populates='cliente')

    def __init__(self, tipo, nombres, apellidos, nit, direccion, celular, correo):
        self.tipo = tipo
        self.nombres = nombres
        self.apellidos = apellidos
        self.nit = nit
        self.direccion = direccion
        self.celular = celular
        self.correo = correo

    # Métodos CRUD
    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Cliente.query.all()

    @staticmethod
    def get_by_id(id_cliente):
        return Cliente.query.get(id_cliente)

    def update(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()
