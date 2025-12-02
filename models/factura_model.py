from database import db
from datetime import datetime

class Factura(db.Model):
    __tablename__ = 'facturas'

    id_factura = db.Column(db.Integer, primary_key=True)
    id_venta = db.Column(db.Integer, db.ForeignKey('ventas.id_venta'))
    numero_factura = db.Column(db.String(50), unique=True, nullable=False)
    fecha_emision = db.Column(db.DateTime, default=datetime.utcnow)
    nombre_razon_social = db.Column(db.String(100), nullable=False)   # nombre del cliente
    nit_ci_cex = db.Column(db.String(20), nullable=False)             # NIT o CI del cliente
    cod_cliente = db.Column(db.String(50), nullable=True)
    subtotal = db.Column(db.Numeric(10,2), nullable=False)
    descuento = db.Column(db.Numeric(10,2), default=0)
    monto_gift_card = db.Column(db.Numeric(10,2), default=0)
    monto_a_pagar = db.Column(db.Numeric(10,2), nullable=False)
    importe_base_credito_fiscal = db.Column(db.Numeric(10,2), nullable=False)
    literal_monto = db.Column(db.Text, nullable=True)                 # monto en palabras
    estado = db.Column(db.String(20), default="emitida")              # emitida, anulada
    tipo = db.Column(db.String(20), nullable=False)                   # electrónica / impresa

    # Relación con venta
    venta = db.relationship('Venta', back_populates='factura')

    def __init__(self, id_venta, numero_factura, nombre_razon_social, nit_ci_cex,
                 subtotal, descuento, monto_gift_card, monto_a_pagar,
                 importe_base_credito_fiscal, literal_monto, tipo):
        self.id_venta = id_venta
        self.numero_factura = numero_factura
        self.nombre_razon_social = nombre_razon_social
        self.nit_ci_cex = nit_ci_cex
        self.subtotal = subtotal
        self.descuento = descuento
        self.monto_gift_card = monto_gift_card
        self.monto_a_pagar = monto_a_pagar
        self.importe_base_credito_fiscal = importe_base_credito_fiscal
        self.literal_monto = literal_monto
        self.tipo = tipo

    # Métodos CRUD
    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Factura.query.all()

    @staticmethod
    def get_by_id(id_factura):
        return Factura.query.get(id_factura)

    def update(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()

    # Método auxiliar para generar factura desde una venta
    @staticmethod
    def crear_desde_venta(venta, numero_factura, descuento=0, gift_card=0):
        subtotal = venta.total
        monto_a_pagar = subtotal - descuento - gift_card
        factura = Factura(
            id_venta=venta.id_venta,
            numero_factura=numero_factura,
            nombre_razon_social=f"{venta.cliente.nombres} {venta.cliente.apellidos}",
            nit_ci_cex=venta.cliente.nit,
            subtotal=subtotal,
            descuento=descuento,
            monto_gift_card=gift_card,
            monto_a_pagar=monto_a_pagar,
            importe_base_credito_fiscal=monto_a_pagar,
            literal_monto=f"{monto_a_pagar} bolivianos",
            tipo=venta.tipo_factura
        )
        db.session.add(factura)
        db.session.commit()
        return factura
