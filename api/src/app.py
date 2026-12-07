import os
from flask import Flask, jsonify, request

app = Flask(__name__)
DOCUMENTS = [
    {"id": "DOC-001", "title": "Manual de procedimientos administrativos", "category": "Procedimientos", "version": "2.1", "date": "2026-11-24", "status": "Vigente"},
    {"id": "DOC-002", "title": "Política de gestión documental", "category": "Políticas", "version": "3.0", "date": "2026-11-18", "status": "Vigente"},
    {"id": "DOC-003", "title": "Formulario de solicitud interna", "category": "Formularios", "version": "1.2", "date": "2026-11-10", "status": "Vigente"},
    {"id": "DOC-004", "title": "Guía de control de versiones", "category": "Guías", "version": "1.0", "date": "2026-11-05", "status": "En revisión"},
    {"id": "DOC-005", "title": "Procedimiento de aprobación documental", "category": "Procedimientos", "version": "2.0", "date": "2026-10-28", "status": "Vigente"},
    {"id": "DOC-006", "title": "Registro de distribución de documentos", "category": "Formularios", "version": "1.1", "date": "2026-10-21", "status": "Vigente"},
    {"id": "DOC-007", "title": "Política de acceso a información", "category": "Políticas", "version": "1.4", "date": "2026-10-15", "status": "En revisión"},
    {"id": "DOC-008", "title": "Guía de archivo y conservación", "category": "Guías", "version": "2.2", "date": "2026-10-09", "status": "Vigente"},
]

@app.get('/health')
def health():
    return jsonify(status='ok', service='docuflow-api', version=os.getenv('APP_VERSION', '1.0.0'))

@app.get('/api/documentos')
def documents():
    category = request.args.get('categoria', '').strip().casefold()
    query = request.args.get('q', '').strip().casefold()
    result = [d for d in DOCUMENTS if (not category or d['category'].casefold() == category) and (not query or query in (d['title'] + ' ' + d['id']).casefold())]
    return jsonify(documentos=result, total=len(result))
