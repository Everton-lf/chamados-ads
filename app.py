from flask import Flask, jsonify
from flask import request
from flasgger import Swagger

app = Flask(__name__)

#criar a documentação da API
swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados",
        "version": "1.0.0",
        "description": "Projeto da disciplina de Desenvolvimento de Software para Web ADS0021"
    }
})

chamados = [];
proximo_id = 1;

@app.get('/')
def inicio():
    return {
        "mensagem": "API de chamados em funcionamento"
    }

@app.get('/chamados')
def listar_chamados():
    """Listar chamados
    ---
    responses:
      200:
        description: Lista de chamados
    """
    return jsonify(chamados)

@app.get('/chamados/<int:id>')
def obter_chamado(id):
    """Consultar chamado pelo ID
    ---
    parameters:
      - name: id
        in: path
        required: true
        type: integer
    responses:
      200:
        description: Chamado encontrado
      404:
        description: Chamado não encontrado
    """
    chamado = next((c for c in chamados if c["id"] == id), None)
    
    if chamado:
        return chamado
    else:
        return {"mensagem": "Chamado não encontrado"}, 404
    
@app.post('/chamados')
def criar_chamado():
    """Cadastrar um novo chamado
    Esta rota cadastra um novo chamado no sistema.
    ---
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            titulo:
              type: string
              example: "Problema no sistema"
            descricao:
              type: string
              example: "O sistema está apresentando erros ao tentar salvar os dados."
            solicitante:
              type: string
              example: "João da Silva"
            prioridade:
              type: string
              example: "Alta"
    responses:
      201:
        description: Chamado criado com sucesso
      400:
        description: Dados inválidos
    """
    
    global proximo_id
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return {"mensagem": "Dados inválidos"}, 400

    chamado = {**data, "id": proximo_id, "status": "aberto"}
    chamados.append(chamado)
    proximo_id += 1

    return jsonify({
        "mensagem": "Chamado criado com sucesso",
        "id": chamado["id"]
    }), 201


@app.put('/chamados/<int:chamado_id>')
def update_chamado(chamado_id):
    """Atualizar um chamado
    ---
    parameters:
      - name: chamado_id
        in: path
        required: true
        type: integer
      - name: body
        in: body
        required: true
        schema:
          type: object
    responses:
      200:
        description: Chamado atualizado com sucesso
      404:
        description: Chamado não encontrado
    """
    #1 localizar o chamado pelo id
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            #2 atualizar o chamado com os dados recebidos
            data = request.get_json(silent=True)
            if not isinstance(data, dict):
                return {"mensagem": "Dados inválidos"}, 400
            #3 atualizar o chamado com os dados recebidos
            chamados[indice] = {**chamado, **data, "id": chamado_id}
            #4 retornar a resposta de sucesso
            return jsonify({
                "mensagem": "Chamado atualizado com sucesso",
                "id": chamado_id
            }), 200

    #5 caso o chamado não seja encontrado, retornar erro 404
    return {"mensagem": "Chamado não encontrado"}, 404


@app.delete('/chamados/<int:chamado_id>')
def delete_chamado(chamado_id):
    """Excluir um chamado
    ---
    parameters:
      - name: chamado_id
        in: path
        required: true
        type: integer
    responses:
      204:
        description: Chamado excluído com sucesso
      404:
        description: Chamado não encontrado
    """
    #1 localizar o chamado pelo id
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            #2 remover o chamado da lista
            chamados.pop(indice)
            #3 retornar a resposta de sucesso
            return '', 204

    #4 caso o chamado não seja encontrado, retornar erro 404
    return {"mensagem": "Chamado não encontrado"}, 404