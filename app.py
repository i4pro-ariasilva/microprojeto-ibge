import requests

IBGE_API_URL = "https://servicodados.ibge.gov.br/api/v1/localidades/municipios"

def fetch_municipios():
    """
    Busca a lista de municípios da API do IBGE.
    Retorna a lista de municípios em formato JSON ou None em caso de erro.
    """
    response = requests.get(IBGE_API_URL)
    if response.status_code != 200:
        return None
    return response.json()

def find_municipios_by_nome(nome):
    """
    Procura municípios pelo nome exato informado.
    Retorna uma lista de dicionários com id, nome e estado do município correspondente.
    Em caso de erro na API, retorna None e uma mensagem de erro.
    """
    municipios = fetch_municipios()
    if municipios is None:
        return None, 'Erro ao acessar a API do IBGE.'
    resultado = []
    for municipio in municipios:
        microrregiao = municipio.get('microrregiao')
        mesorregiao = microrregiao.get('mesorregiao') if microrregiao else None
        uf = mesorregiao.get('UF') if mesorregiao else None
        estado_nome = uf.get('nome') if uf else None

        if municipio.get('nome', '').lower() == nome.lower() and estado_nome:
            resultado.append({
                'id': municipio['id'],
                'nome': municipio['nome'],
                'estado': estado_nome
            })
    return resultado, None

def find_municipios_by_uf(uf):
    """
    Procura municípios pela sigla da unidade federativa (UF).
    Retorna uma lista de dicionários com id e nome dos municípios encontrados.
    Em caso de erro na API, retorna None e uma mensagem de erro.
    """
    municipios = fetch_municipios()
    if municipios is None:
        return None, 'Erro ao acessar a API do IBGE.'
    resultado = []
    for municipio in municipios:
        microrregiao = municipio.get('microrregiao')
        mesorregiao = microrregiao.get('mesorregiao') if microrregiao else None
        uf_get = mesorregiao.get('UF') if mesorregiao else None
        sigla = uf_get.get('sigla') if uf_get else None

        if sigla and sigla.lower() == uf.lower():
            resultado.append({
                'id': municipio['id'],
                'nome': municipio['nome']
            })
    return resultado, None
