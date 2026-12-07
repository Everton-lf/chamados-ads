# Chamados ADS

## Estudante

Everton Lucas Fernandes - Matricula 2025017020

## Objetivo do projeto

API CRUD simples para gerenciamento de chamados em memória.

## Requisitos

- Python 3.13 ou superior
- [uv](https://docs.astral.sh/uv/) instalado

## Instalação

Na pasta do projeto, sincronize as dependências a partir do arquivo de lock:

```bash
uv sync --locked
```

## Execução

Inicie o servidor Flask:

```bash
uv run flask --app app run
```

Para reiniciar com recarregamento automático durante o desenvolvimento:

```bash
uv run flask --app app run --debug
```

## Endereços

- Aplicação: http://127.0.0.1:5000/
- Swagger UI: http://127.0.0.1:5000/apidocs/
- Especificação Swagger JSON: http://127.0.0.1:5000/apispec_1.json

A rota inicial (`/`) retorna:

```json
{
  "mensagem": "API de chamados em funcionamento"
}
```

## Endpoints

| Método | Endpoint | Descrição | Status de sucesso |
|---|---|---|---|
| `GET` | `/` | Verifica se a API está em funcionamento | `200` |
| `GET` | `/chamados` | Lista todos os chamados | `200` |
| `POST` | `/chamados` | Cadastra um chamado | `201` |
| `GET` | `/chamados/{id}` | Consulta um chamado pelo ID | `200` |
| `PUT` | `/chamados/{id}` | Atualiza um chamado pelo ID | `200` |
| `DELETE` | `/chamados/{id}` | Exclui um chamado pelo ID | `204` |

IDs inexistentes retornam `404` com:

```json
{
  "mensagem": "Chamado não encontrado"
}
```

## Exemplo de cadastro

```bash
curl -X POST http://127.0.0.1:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{"titulo":"Problema no sistema","descricao":"Erro ao salvar dados","solicitante":"João da Silva","prioridade":"Alta"}'
```

Os dados são mantidos apenas na memória. Reiniciar o servidor limpa todos os chamados.

## Testes manuais

O roteiro completo está registrado em [TESTES.md](TESTES.md).
