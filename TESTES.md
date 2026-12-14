# Registro de testes do CRUD

## Ambiente

- Data: 14/12/2026.
- Python 3.13, Flask e SQLite.
- Requisições HTTP enviadas ao servidor local; a especificação Swagger foi consultada em `/apispec_1.json`.
- Banco temporário isolado do banco local em `instance/`.
- O processo Flask foi encerrado e iniciado novamente entre as etapas de persistência.

## Resultados

1. `GET /chamados` sem registros: retornou `200` e `[]`.
2. `GET /apispec_1.json`: retornou `200`.
3. Dois `POST /chamados`: ambos retornaram `201` com os chamados completos e status `aberto`. Os IDs retornados nesta execução foram `1` e `2`; esses valores foram capturados das respostas e usados nas requisições seguintes.
4. `GET /chamados` após os cadastros: retornou os dois IDs cadastrados.
5. Após reiniciar o servidor, `GET` do primeiro ID: retornou `200` com o registro persistido.
6. `PUT` do primeiro ID com título, descrição, solicitante, prioridade e status: retornou `200`, preservou o ID e devolveu os campos atualizados. O segundo chamado continuou inalterado.
7. `GET`, `PUT` e `DELETE` usando um ID inexistente calculado a partir dos IDs retornados: cada operação retornou `404`.
8. `PUT` com valor numérico em campo textual: retornou `400`.
9. Após reiniciar o servidor, `GET` do primeiro ID confirmou que os dados do PUT, inclusive o status `em atendimento`, estavam persistidos.
10. `DELETE` do primeiro ID: retornou `204` sem corpo.
11. Após reiniciar novamente, `GET` do ID excluído retornou `404`; o segundo chamado continuou disponível e a listagem continha apenas esse registro.

**Resultado geral:** todos os cenários registrados passaram.