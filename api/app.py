#pregunta 2 / Semana 6
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app) # habilitamos CORS para que el navegador no bloquee la conexion

# Endpoint de estado del servicio (healthcheck)
@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok", "mensaje": "Servicio funcionando correctamente"}), 200

# Endpoint contextual (catálogo de documentos)
@app.route('/api/documentos', methods=['GET'])
def get_documentos():
    # Datos simulados para la unidad administrativa
    documentos = [
        {"id": 1, "nombre": "Informe_Mensual.pdf", "categoria": "Informes"},
        {"id": 2, "nombre": "Manual_Usuario.docx", "categoria": "Manuales"},
        {"id": 3, "nombre": "Contrato_Servicio.pdf", "categoria": "Contratos"}
    ]
    return jsonify({
        "estado": "exito", 
        "datos": documentos
    }), 200

if __name__ == '__main__':
    # Corre en el puerto 5000 y escucha en todas las interfaces de la red interna
    app.run(host='0.0.0.0', port=5000)