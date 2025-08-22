from flask import Flask, request, jsonify
from sqlalchemy.orm import Session
from database import Session, init_db, Deudores
import requests
from datetime import datetime

app = Flask(__name__)
session = Session()

init_db()

@app.route("/consultar/<dni>", methods=["GET"])
def consultar_usuario(dni):
    try:
        response = requests.get(f"http://127.0.0.1:5001/banco/deudor/{dni}")
        if response.status_code != 200:
            return jsonify({"error": "No encontrado en API externa"}), 404

        data = response.json()

        usuario = session.query(Deudores).filter_by(dni=dni).first()

        if usuario:

            usuario.nombre = data["nombre"]
            usuario.deuda = data["deuda"]
            usuario.fecha_vencimiento = datetime.strptime(data["fecha_vencimiento"], "%Y-%m-%d").date()
            usuario.estado = data["estado"]
        else:
            
            usuario = Deudores(
                dni=data["dni"],
                nombre=data["nombre"],
                deuda=data["deuda"],
                fecha_vencimiento=datetime.strptime(data["fecha_vencimiento"], "%Y-%m-%d").date(),
                estado=data["estado"]
            )
            session.add(usuario)

        session.commit()
        session.close()

        return jsonify(data)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/actualizar/<dni>", methods=["PUT"])
def actualizar_usuario(dni):
    try:
        data = request.get_json()
        nuevo_estado = data.get("nuevo_estado")
        fecha_promesa = data.get("fecha_promesa")

        usuario = session.query(Deudores).filter_by(dni=dni).first()

        if not usuario:
            return jsonify({"error": "Usuario no encontrado"}), 404

        if nuevo_estado == "promesa_pago" and fecha_promesa:
            usuario.estado = nuevo_estado
            usuario.fecha_vencimiento = datetime.strptime(fecha_promesa, "%Y-%m-%d").date()
        else:
            usuario.estado = nuevo_estado

        session.commit()
        session.close()

        return jsonify({"mensaje": f"Estado actualizado a {nuevo_estado}"})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/historial/<dni>", methods=["GET"])
def historial_usuario(dni):
    try:
        usuario = session.query(Deudores).filter_by(dni=dni).first()
        session.close()

        if not usuario:
            return jsonify({"error": "Usuario no encontrado"}), 404

        return jsonify({
            "dni": usuario.dni,
            "nombre": usuario.nombre,
            "deuda": float(usuario.deuda),
            "fecha_vencimiento": str(usuario.fecha_vencimiento),
            "estado": usuario.estado
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(port=5000, debug=True)
