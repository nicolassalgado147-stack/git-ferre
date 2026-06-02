from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def inicio():
    return jsonify({"modulo": "Control de Inventario Ferretero v1.0"})

# ENDPOINT SABOTEADO (Tu error diferente para la entrega)
@app.route('/api/productos/costo')
def calcular_costo_unitario():
    lote_total = 850000
    factor_ajuste = 5  # Esto causará el ZeroDivisionError de forma única
    
    costo_final = lote_total / factor_ajuste
    return jsonify({"costo_unitario": costo_final})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000) # Desplegado y revisado con éxito
