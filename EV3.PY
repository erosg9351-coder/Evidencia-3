import csv
import json
import sqlite3
import xml.etree.ElementTree as ET

# -----------------------------
# Datos de ejemplo
# -----------------------------
ventas = [
    {"ID_Venta": 1001, "Cliente": "Ana López", "Producto": "Laptop", "Precio": 1200, "Fecha": "2025-11-20"},
    {"ID_Venta": 1002, "Cliente": "Juan Pérez", "Producto": "Smartphone", "Precio": 800, "Fecha": "2025-11-21"}
]

# -----------------------------
# Exportación a CSV
# -----------------------------
with open("ventas.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=ventas[0].keys())
    writer.writeheader()
    writer.writerows(ventas)

# -----------------------------
# Exportación a JSON
# -----------------------------
with open("ventas.json", "w", encoding="utf-8") as f:
    json.dump({"Ventas": ventas}, f, indent=4, ensure_ascii=False)

# -----------------------------
# Exportación a XML
# -----------------------------
root = ET.Element("Ventas")
for v in ventas:
    venta_elem = ET.SubElement(root, "Venta")
    for key, value in v.items():
        child = ET.SubElement(venta_elem, key)
        child.text = str(value)

tree = ET.ElementTree(root)
tree.write("ventas.xml", encoding="utf-8", xml_declaration=True)

# -----------------------------
# Importación desde CSV
# -----------------------------
with open("ventas.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    ventas_csv = [row for row in reader]

# -----------------------------
# Importación desde JSON
# -----------------------------
with open("ventas.json", "r", encoding="utf-8") as f:
    data_json = json.load(f)
    ventas_json = data_json["Ventas"]

# -----------------------------
# Importación desde XML
# -----------------------------
tree = ET.parse("ventas.xml")
root = tree.getroot()
ventas_xml = []
for venta_elem in root.findall("Venta"):
    venta = {child.tag: child.text for child in venta_elem}
    ventas_xml.append(venta)

# -----------------------------
# Almacenamiento en base de datos relacional (SQLite)
# -----------------------------
conn = sqlite3.connect("ventas.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Ventas (
    ID_Venta INTEGER PRIMARY KEY,
    Cliente TEXT,
    Producto TEXT,
    Precio REAL,
    Fecha TEXT
)
""")

# Insertar datos (ejemplo desde JSON)
for v in ventas_json:
    cursor.execute("""
    INSERT OR REPLACE INTO Ventas (ID_Venta, Cliente, Producto, Precio, Fecha)
    VALUES (?, ?, ?, ?, ?)
    """, (v["ID_Venta"], v["Cliente"], v["Producto"], v["Precio"], v["Fecha"]))

conn.commit()

# Consultar datos almacenados
cursor.execute("SELECT * FROM Ventas")
rows = cursor.fetchall()
for row in rows:
    print(row)

conn.close()