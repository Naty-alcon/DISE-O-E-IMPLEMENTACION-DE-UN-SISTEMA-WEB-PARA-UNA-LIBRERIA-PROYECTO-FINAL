from database import db
from werkzeug.security import generate_password_hash, check_password_hash

class Usuario(db.Model):
    __tablename__ = 'usuarios'

    id_usuario = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    apellido = db.Column(db.String(100), nullable=False)
    usuario = db.Column(db.String(50), unique=True, nullable=False)  # nombre de acceso
    password = db.Column(db.String(200), nullable=False)             # hash de la contraseña
    rol = db.Column(db.String(50), nullable=False)                   # administrador, vendedor, cajero
    email = db.Column(db.String(100), nullable=True)
    celular = db.Column(db.String(20), nullable=True)
    estado = db.Column(db.String(20), default="activo")              # activo / inactivo

    # Relación con sucursal
    id_sucursal = db.Column(db.Integer, db.ForeignKey('sucursales.id_sucursal'))
    sucursal = db.relationship('Sucursal', back_populates='usuarios')

    # Relación con ventas
    ventas = db.relationship('Venta', back_populates='usuario')

    # ❌ Se elimina la relación con compras porque no hay FK en la tabla compras
    # compras = db.relationship('Compra', back_populates='usuario')

    def __init__(self, nombre, apellido, usuario, password, rol, email, celular, id_sucursal, estado="activo"):
        self.nombre = nombre
        self.apellido = apellido
        self.usuario = usuario
        self.set_password(password)  # Guardamos el hash
        self.rol = rol
        self.email = email
        self.celular = celular
        self.id_sucursal = id_sucursal
        self.estado = estado

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)

    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Usuario.query.all()

    @staticmethod
    def get_by_id(id_usuario):
        return Usuario.query.get(id_usuario)

    def update(self, **kwargs):
        for key, value in kwargs.items():
            if key == "password":
                self.set_password(value)
            else:
                setattr(self, key, value)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()
