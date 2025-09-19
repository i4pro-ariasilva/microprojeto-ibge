import json
from unittest.mock import patch
from app import app

def test_get_municipio_codigo_missing_nome():
    client = app.test_client()
    resp = client.get('/municipio')
    assert resp.status_code == 400
    assert resp.get_json() == {'erro': 'Parâmetro "nome" é obrigatório.'}

@patch('app.requests.get')
def test_get_municipio_codigo_not_found(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = [
        {'id': 1, 'nome': 'CidadeX', 'microrregiao': None}
    ]
    client = app.test_client()
    resp = client.get('/municipio?nome=Inexistente')
    assert resp.status_code == 404
    assert resp.get_json() == {'erro': 'Município não encontrado.'}

@patch('app.requests.get')
def test_get_municipios_por_uf_empty_result(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = [
        {'id': 1, 'nome': 'CidadeY', 'microrregiao': {
            'mesorregiao': {'UF': {'nome': 'OutroEstado'}}
        }}
    ]
    client = app.test_client()
    resp = client.get('/municipios_por_uf?uf=EstadoInexistente')
    assert resp.status_code == 404
    assert resp.get_json() == {'erro': 'UF não encontrada ou sem municípios.'}