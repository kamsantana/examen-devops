import os
import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)

APP_NAME = os.getenv("APP_NAME")
APP_VERSION = os.getenv("APP_VERSION")

DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")

def get_connection():
    return psycopg2.connect(
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT
    )

@app.route('/')
def home():

    try:
        conn = get_connection()
        conn.close()
        estado = "Conectado"
    except:
        estado = "Error de conexión"

    return {
        "Aplicacion": APP_NAME,
        "Version": APP_VERSION,
        "PostgreSQL": estado
    }

@app.route('/productos')
def productos():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM productos")

    datos = cur.fetchall()

    productos = []

    for p in datos:
        productos.append({
            "id": p[0],
            "nombre": p[1],
            "precio": float(p[2]),
            "stock": p[3]
        })

    cur.close()
    conn.close()

    return jsonify(productos)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)