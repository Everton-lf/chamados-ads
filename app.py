from flask import Flask, jsonify
from flask import request
from flasgger import Swagger
from pathlib import Path
from db import init_app, get_db

app = Flask(__name__)

#Criar uma pasta para armazenar o banco de dados
Path(app.instance_path).mkdir(parents=True, exist_ok=True)

#Configurar o caminho do banco de dados
app.config['DATABASE'] = str(Path(app.instance_path) / 'chamados.sqlite')

#Inicializar o banco de dados
init_app(app)




#criar a documentação da API
swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados",
        "version": "1.0.0",
        "description": "Projeto da disciplina de Desenvolvimento de Software para Web ADS0021"
    }
})

def validar_dados(dados, campos):
      if not isinstance(dados, dict):
          return "Envie um objeto JSON válido."
      for campo in campos:
          valor = dados.get(campo, None)
          if not isinstance(valor, str) or not valor.strip():
              return f"O campo '{campo}' é obrigatório e deve ser uma string não vazia."
      return None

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
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
              titulo:
                type: string
              descricao:
                type: string
              solicitante:
                type: string
              prioridade:
                type: string
              status:
                type: string
    """
    #retornar a lista de chamados
    db = get_db()
    chamados = db.execute("SELECT * FROM chamados").fetchall()

    return jsonify([dict(chamado) for chamado in chamados]), 200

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
        schema:
          type: object
          properties:
            id:
              type: integer
            titulo:
              type: string
            descricao:
              type: string
            solicitante:
              type: string
            prioridade:
              type: string
            status:
              type: string
      404:
        description: Chamado não encontrado
    """
    db = get_db()
    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (id,)).fetchone()

    if chamado:
        return jsonify(dict(chamado)), 200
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
          required: [titulo, descricao, solicitante, prioridade]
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
    produces:
      - application/json
    responses:
      201:
        description: Chamado criado com sucesso
        schema:
          type: object
          properties:
            id:
              type: integer
            titulo:
              type: string
            descricao:
              type: string
            solicitante:
              type: string
            prioridade:
              type: string
            status:
              type: string
      400:
        description: Dados inválidos
    """
    dados = request.get_json(silent=True)

    #Validar dados recebidos
    campos_obrigatorios = ["titulo", "descricao", "solicitante", "prioridade"]
    erro_validacao = validar_dados(dados, campos_obrigatorios)

    if erro_validacao:
        return {"mensagem": erro_validacao}, 400

    #Salvar no banco de dados
    db = get_db()
    with db:
      cursor = db.execute(
        "INSERT INTO chamados (titulo, descricao, solicitante, prioridade, status) "
        "VALUES (?, ?, ?, ?, ?)",
        (dados["titulo"].strip(), dados["descricao"].strip(),
         dados["solicitante"].strip(), dados["prioridade"].strip(), "aberto")
      )
      chamado_id = cursor.lastrowid

    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (chamado_id,)).fetchone()
    return jsonify(dict(chamado)), 201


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
          required: [titulo, descricao, solicitante, prioridade, status]
          properties:
            titulo:
              type: string
            descricao:
              type: string
            solicitante:
              type: string
            prioridade:
              type: string
            status:
              type: string
    responses:
      200:
        description: Chamado atualizado com sucesso
        schema:
          type: object
          properties:
            id:
              type: integer
            titulo:
              type: string
            descricao:
              type: string
            solicitante:
              type: string
            prioridade:
              type: string
            status:
              type: string
      400:
        description: Dados inválidos
      404:
        description: Chamado não encontrado
    """
    #1 localizar o chamado pelo id
    db = get_db()
    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (chamado_id,)).fetchone()

    if not chamado:
        return {"mensagem": "Chamado não encontrado"}, 404

    #2 atualizar o chamado com os dados recebidos
    data = request.get_json(silent=True)
    campos_obrigatorios = ["titulo", "descricao", "solicitante", "prioridade", "status"]
    erro_validacao = validar_dados(data, campos_obrigatorios)
    if erro_validacao:
      return {"mensagem": erro_validacao}, 400

    #3 atualizar o chamado com os dados recebidos
    with db:
        db.execute(
            "UPDATE chamados SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ? WHERE id = ?",
            (data["titulo"].strip(),
             data["descricao"].strip(),
             data["solicitante"].strip(),
             data["prioridade"].strip(),
             data["status"].strip(),
             chamado_id)
        )

        chamado_atualizado = db.execute(
          "SELECT * FROM chamados WHERE id = ?", (chamado_id,)
        ).fetchone()
        return jsonify(dict(chamado_atualizado)), 200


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
    db = get_db()
    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (chamado_id,)).fetchone()

    if not chamado:
        return {"mensagem": "Chamado não encontrado"}, 404

    #2 remover o chamado da base de dados
    with db:
        db.execute("DELETE FROM chamados WHERE id = ?", (chamado_id,))

    #3 retornar a resposta de sucesso
    return '', 204