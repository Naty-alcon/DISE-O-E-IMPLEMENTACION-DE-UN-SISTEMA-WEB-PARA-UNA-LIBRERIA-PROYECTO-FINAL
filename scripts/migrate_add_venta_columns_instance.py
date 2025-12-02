"""
Script para añadir columnas faltantes a la tabla `ventas` en el sqlite dentro de `instance/rincon_estudiante.db`.
Ejecuta: python .\scripts\migrate_add_venta_columns_instance.py
"""
import os
import shutil
import sqlite3

ROOT = os.path.dirname(os.path.dirname(__file__))
DB_PATH = os.path.join(ROOT, 'instance', 'rincon_estudiante.db')

print('DB path:', DB_PATH)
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