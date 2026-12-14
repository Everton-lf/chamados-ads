# Chamados ADS

API REST para cadastro e gerenciamento de chamados, com persistência em SQLite.

## Requisitos

- Python 3.13 ou superior
- [uv](https://docs.astral.sh/uv/) instalado

## Instalação e inicialização

Na pasta do projeto, instale as dependências travadas no `uv.lock`:

```bash
uv sync --locked
```

Inicialize o banco antes da primeira execução:

```bash
uv run flask --app app init-db
```

O comando cria `instance/chamados.sqlite`. Pode ser executado novamente: as tabelas existentes e seus registros são preservados.

## Executar a API

```bash
uv run flask --app app run
```

A API ficará disponível em `http://127.0.0.1:5000/`.

## Documentação e rotas

Swagger UI: [http://127.0.0.1:5000/apidocs/](http://127.0.0.1:5000/apidocs/)

| Método | Rota | Resultado de sucesso |
|---|---|---|
| `GET` | `/chamados` | `200` e array de chamados (ou `[]`) |
| `POST` | `/chamados` | `201` e chamado criado |
| `GET` | `/chamados/<id>` | `200` e chamado encontrado |
| `PUT` | `/chamados/<id>` | `200` e chamado atualizado |
| `DELETE` | `/chamados/<id>` | `204` sem corpo |

IDs inexistentes nas rotas de consulta, atualização e exclusão retornam `404` com `{"mensagem":"Chamado não encontrado"}`. O ID é gerado pelo SQLite; o status inicial é `aberto`.

## Exemplos JSON

Cadastro (`POST /chamados`):

```json
{
  "titulo": "Problema no sistema",
  "descricao": "Erro ao salvar dados",
  "solicitante": "João da Silva",
  "prioridade": "Alta"
}
```

Atualização completa (`PUT /chamados/<id>`):

```json
{
  "titulo": "Problema no sistema atualizado",
  "descricao": "Erro corrigido, aguardando confirmação",
  "solicitante": "João da Silva",
  "prioridade": "Média",
  "status": "em atendimento"
}
```

Todos os campos enviados devem ser strings não vazias. O PUT preserva o ID e atualiza os cinco campos do chamado.

## Testes

Os cenários executados e seus resultados estão registrados em [TESTES.md](TESTES.md).
