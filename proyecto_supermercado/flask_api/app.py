from flask import Flask, jsonify, request, abort
from flask_cors import CORS
import json
from datetime import datetime
from uuid import uuid4
import os

APP_PORT = 5000
DATAFILE = 'inventario.json'

app = Flask(__name__)
CORS(app)  # permitir consumir desde Django en desarrollo

def read_data():
    if not os.path.exists(DATAFILE):
        with open(DATAFILE, 'w', encoding='utf-8') as f:
            json.dump([], f, ensure_ascii=False, indent=2)
    with open(DATAFILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def write_data(data):
    with open(DATAFILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def validate_product(payload, require_all=True):
    errors = []
    if require_all:
        required = ['nombre', 'categoria', 'precio', 'cantidad']
    else:
        required = []
    for r in required:
        if r not in payload:
            errors.append(f'Missing field: {r}')
    if 'precio' in payload:
        try:
            precio = float(payload['precio'])
            if precio < 0:
                errors.append('precio must be non-negative')
        except Exception:
            errors.append('precio must be a number')
    if 'cantidad' in payload:
        try:
            cantidad = int(payload['cantidad'])
            if cantidad < 0:
                errors.append('cantidad must be non-negative')
        except Exception:
            errors.append('cantidad must be an integer')
    if 'fecha_vencimiento' in payload and payload.get('fecha_vencimiento'):
        try:
            datetime.fromisoformat(payload['fecha_vencimiento'])
        except Exception:
            errors.append('fecha_vencimiento must be ISO format YYYY-MM-DD')
    return errors

@app.route('/productos', methods=['GET'])
def list_products():
    data = read_data()
    return jsonify(data), 200

@app.route('/productos/<product_id>', methods=['GET'])
def get_product(product_id):
    data = read_data()
    for p in data:
        if p['id'] == product_id:
            return jsonify(p), 200
    return jsonify({'error': 'Producto no encontrado'}), 404

@app.route('/productos', methods=['POST'])
def create_product():
    payload = request.json or {}
    errors = validate_product(payload, require_all=True)
    if errors:
        return jsonify({'errors': errors}), 400
    p = {
        'id': str(uuid4()),
        'nombre': payload['nombre'],
        'categoria': payload['categoria'],
        'descripcion': payload.get('descripcion', ''),
        'precio': float(payload['precio']),
        'cantidad': int(payload['cantidad']),
        'fecha_vencimiento': payload.get('fecha_vencimiento') or None,
        'created_at': datetime.utcnow().isoformat()
    }
    data = read_data()
    data.append(p)
    write_data(data)
    return jsonify(p), 201

@app.route('/productos/<product_id>', methods=['PUT'])
def update_product(product_id):
    payload = request.json or {}
    errors = validate_product(payload, require_all=False)
    if errors:
        return jsonify({'errors': errors}), 400
    data = read_data()
    for i, p in enumerate(data):
        if p['id'] == product_id:
            for key in ['nombre', 'categoria', 'descripcion', 'precio', 'cantidad', 'fecha_vencimiento']:
                if key in payload:
                    if key == 'precio':
                        p[key] = float(payload[key])
                    elif key == 'cantidad':
                        p[key] = int(payload[key])
                    else:
                        p[key] = payload[key]
            data[i] = p
            write_data(data)
            return jsonify(p), 200
    return jsonify({'error': 'Producto no encontrado'}), 404

@app.route('/productos/<product_id>', methods=['DELETE'])
def delete_product(product_id):
    data = read_data()
    for i, p in enumerate(data):
        if p['id'] == product_id:
            deleted = data.pop(i)
            write_data(data)
            return jsonify({'deleted': deleted}), 200
    return jsonify({'error': 'Producto no encontrado'}), 404

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=APP_PORT, debug=True)
