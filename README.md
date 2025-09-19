# microprojeto-sprint

Este repositório contém funções em Python para consultar informações de municípios brasileiros utilizando a API do IBGE.

## Funcionalidades
- Buscar municípios pelo nome
- Listar municípios de um estado

## Como usar
1. Instale as dependências:
   ```bash
   pip install requests
   ```
2. Importe e utilize as funções `find_municipios_by_nome` e `find_municipios_by_uf` no seu código Python.

## Exemplo
```python
from app import find_municipios_by_nome

resultado, erro = find_municipios_by_nome('São Paulo')
if erro:
    print(erro)
else:
    print(resultado)
```

---

API de dados: [IBGE Localidades](https://servicodados.ibge.gov.br/api/docs/localidades)
