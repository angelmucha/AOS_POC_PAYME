from flask import Flask, jsonify

app = Flask(__name__)

deudores_externos = {
    "12345678": {
        "dni": "12345678",
        "nombre": "Juan Pérez",
        "deuda": 1200.50,
        "fecha_vencimiento": "2025-09-10",
        "estado": "pendiente"
    },
    "87654321": {
        "dni": "87654321",
        "nombre": "María López",
        "deuda": 800.00,
        "fecha_vencimiento": "2025-09-05",
        "estado": "pendiente"
    }
}

@app.route("/banco/deudor/<dni>", methods=["GET"])
def obtener_deudor(dni):
    deudor = deudores_externos.get(dni)
    if not deudor:
        return jsonify({"error": "Deudor no encontrado"}), 404
    return jsonify(deudor)

if __name__ == "__main__":
    app.run(port=5001, debug=True)
