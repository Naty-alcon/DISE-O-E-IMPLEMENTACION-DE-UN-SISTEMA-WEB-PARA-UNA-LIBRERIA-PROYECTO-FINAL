"""
Script seguro para añadir columnas faltantes a la tabla `ventas` en sqlite.
Uso (PowerShell):
    python .\scripts\migrate_add_venta_columns.py

El script:
- hace backup del archivo sqlite (crea copia .bak)
- comprueba las columnas existentes con PRAGMA
- ejecuta ALTER TABLE ADD COLUMN para cada columna faltante

NOTA: Haz un backup manual antes si lo prefieres.
"""
import os
import shutil
import sqlite3

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'rincon_estudiante.db')

if not os.path.exists(DB_PATH):
    print(f"Error: no se encontró la base de datos en {DB_PATH}")
    raise SystemExit(1)

# Backup
bak_path = DB_PATH + '.bak'
if not os.path.exists(bak_path):
    shutil.copy2(DB_PATH, bak_path)
    print(f"Backup creado: {bak_path}")
else:
    print(f"Backup ya existe: {bak_path}")

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

# Obtener columnas actuales
cur.execute("PRAGMA table_info('ventas')")
cols = [row[1] for row in cur.fetchall()]
print('Columnas actuales en ventas:', cols)

# Definir columnas a añadir: (name, sql_type, default_clause)
columns_to_add = [
    ('estado_pago', "TEXT", "DEFAULT 'pendiente'"),
    ('metodo_pago', "TEXT", "DEFAULT NULL"),
    ('referencia_pago', "TEXT", "DEFAULT NULL"),
    ('pagado', "INTEGER", "DEFAULT 0")
]

changed = False
for name, sql_type, default in columns_to_add:
    if name in cols:
        print(f"- La columna '{name}' ya existe. Omitiendo.")
        continue
    sql = f"ALTER TABLE ventas ADD COLUMN {name} {sql_type} {default};"
    print(f"Ejecutando: {sql}")
    cur.execute(sql)
    changed = True

if changed:
    conn.commit()
    print("Columnas añadidas correctamente.")
else:
    print("No fue necesario hacer cambios.")

conn.close()
print('Listo. Reinicia la aplicación.')
