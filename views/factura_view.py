from flask import render_template

def list(facturas):
    return render_template("facturas/index.html", facturas=facturas)

def show(factura):
    return render_template("facturas/show.html", factura=factura)
