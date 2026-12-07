from src.app import app

def test_health():
    r = app.test_client().get('/health')
    assert r.status_code == 200
    assert r.json['status'] == 'ok'

def test_documentos():
    r = app.test_client().get('/api/documentos')
    assert r.status_code == 200
    assert r.json['total'] == 8
    assert all({'id', 'title', 'category', 'version', 'date', 'status'} <= d.keys() for d in r.json['documentos'])

def test_category():
    r = app.test_client().get('/api/documentos?categoria=Políticas')
    assert r.json['total'] == 2
    assert all(d['category'] == 'Políticas' for d in r.json['documentos'])

def test_search():
    assert app.test_client().get('/api/documentos?q=DOC-001').json['total'] == 1
    assert app.test_client().get('/api/documentos?q=inexistente').json['total'] == 0
