from flask import Flask, jsonify
import os
import socket

app = Flask(__name__)
estado_saludable = True


@app.route("/")
def inicio():
    nombre_pod = socket.gethostname()
    return jsonify({
        "mensaje": "Aplicación operando correctamente en Kubernetes",
        "pod": nombre_pod,
        "estado": "ACTIVO"
    }), 200


@app.route("/health")
def health_check():
    """Endpoint consultado por Kubernetes (livenessProbe / readinessProbe)."""
    if estado_saludable:
        return jsonify({"status": "healthy"}), 200
    return jsonify({"status": "unhealthy"}), 500


@app.route("/crash")
def simular_fallo():
    """Simula un fallo crítico en el contenedor para probar el Self-Healing de K8s."""
    global estado_saludable
    estado_saludable = False
    return jsonify({
        "alerta": "Fallo simulado activado. Kubernetes reiniciará este Pod pronto."
    }), 500


if __name__ == "__main__":
    puerto = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=puerto)
