import sqlite3
import os
DB = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'rincon_estudiante.db')
print('DB path:', DB)
if not os.path.exists(DB):
    print('Database not found')
    raise SystemExit(1)
conn = sqlite3.connect(DB)
cur = conn.cursor()
cur.execute("PRAGMA table_info('ventas')")
rows = cur.fetchall()
print('ventas table columns:')
for r in rows:
    print(r)
conn.close()
