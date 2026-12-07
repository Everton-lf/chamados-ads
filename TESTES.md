# Testes Manuais do CRUD

Ambiente testado:

- Servidor iniciado em `http://127.0.0.1:5000`
- Documentação executada em `http://127.0.0.1:5000/apidocs/`
- Os chamados foram criados com IDs dinâmicos retornados pela API.

## 1. Listar sem registros

- **Operação executada:** `GET /chamados`.
- **Resultado esperado:** `200` e array vazio.
- **Status e resultado observados:** `200 OK`; corpo `[]`.
- **Resultado:** Sucesso.

## 2. Cadastrar dois chamados diferentes

### Primeiro cadastro

- **Operação executada:** `POST /chamados`.
- **JSON enviado:**

```json
{
  "titulo": "Problema no acesso",
  "descricao": "Não consigo acessar o sistema",
  "solicitante": "Maria Silva",
  "prioridade": "Alta"
}
```

- **Resultado esperado:** `201`, ID distinto e status inicial `aberto`.
- **Status e resultado observados:** `201 Created`; `{"id":1,"mensagem":"Chamado criado com sucesso"}`. Ao consultar o registro, o status observado foi `aberto`.
- **Resultado:** Sucesso.

### Segundo cadastro

- **Operação executada:** `POST /chamados`.
- **JSON enviado:**

```json
{
  "titulo": "Erro de impressão",
  "descricao": "Impressora não responde",
  "solicitante": "João Souza",
  "prioridade": "Media"
}
```

- **Resultado esperado:** `201`, ID distinto e status inicial `aberto`.
- **Status e resultado observados:** `201 Created`; `{"id":2,"mensagem":"Chamado criado com sucesso"}`. Ao consultar o registro, o status observado foi `aberto`.
- **Resultado:** Sucesso.

## 3. Listar os chamados

- **Operação executada:** `GET /chamados`.
- **Resultado esperado:** os dois registros cadastrados.
- **Status e resultado observados:** `200 OK`; a resposta continha os dois registros, com IDs `1` e `2` e status `aberto`.
- **Resultado:** Sucesso.

## 4. Consultar cada chamado pelo ID

- **Operação executada:** `GET /chamados/1` e `GET /chamados/2`.
- **Resultado esperado:** `200` e dados correspondentes a cada ID.
- **Status e resultado observados:** ambos retornaram `200 OK`, com os dados correspondentes aos IDs `1` e `2`.
- **Resultado:** Sucesso.

## 5. Atualizar o primeiro chamado

- **Operação executada:** `PUT /chamados/1`.
- **JSON enviado:**

```json
{
  "titulo": "Problema no acesso atualizado",
  "descricao": "Usuário recuperou o acesso",
  "prioridade": "Baixa",
  "status": "em atendimento"
}
```

- **Resultado esperado:** `200`, mesmo ID e campos atualizados.
- **Status e resultado observados:** `200 OK`; `{"id":1,"mensagem":"Chamado atualizado com sucesso"}`.
- **Resultado:** Sucesso.

## 6. Consultar os dois chamados novamente

- **Operação executada:** `GET /chamados/1` e `GET /chamados/2`.
- **Resultado esperado:** primeiro chamado atualizado e segundo preservado.
- **Status e resultado observados:** ambos retornaram `200 OK`; o registro `1` continha os campos atualizados e o registro `2` permaneceu sem alterações.
- **Resultado:** Sucesso.

## 7. Excluir o primeiro chamado

- **Operação executada:** `DELETE /chamados/1`.
- **Resultado esperado:** `204`, sem corpo.
- **Status e resultado observados:** `204 NO CONTENT`, sem corpo na resposta.
- **Resultado:** Sucesso.

## 8. Consultar o chamado excluído

- **Operação executada:** `GET /chamados/1`.
- **Resultado esperado:** `404` e mensagem JSON informando que não foi encontrado.
- **Status e resultado observados:** `404 NOT FOUND`; `{"mensagem":"Chamado não encontrado"}`.
- **Resultado:** Sucesso.

## 9. Listar novamente

- **Operação executada:** `GET /chamados`.
- **Resultado esperado:** apenas o segundo chamado.
- **Status e resultado observados:** `200 OK`; a resposta continha somente o registro com ID `2`.
- **Resultado:** Sucesso.

## 10. Atualizar e excluir um ID inexistente

### Atualização inexistente

- **Operação executada:** `PUT /chamados/999`.
- **JSON enviado:**

```json
{
  "titulo": "Não deve ser criado"
}
```

- **Resultado esperado:** `404`, sem alterar registros existentes.
- **Status e resultado observados:** `404 NOT FOUND`; `{"mensagem":"Chamado não encontrado"}`.
- **Resultado:** Sucesso.

### Exclusão inexistente

- **Operação executada:** `DELETE /chamados/999`.
- **Resultado esperado:** `404`, sem alterar registros existentes.
- **Status e resultado observados:** `404 NOT FOUND`; `{"mensagem":"Chamado não encontrado"}`. O registro `2` permaneceu na listagem.
- **Resultado:** Sucesso.




