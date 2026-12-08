from flask import Flask, request
from flasgger import Swagger

# criando a aplicação flask, ou seja, nossa API
app = Flask(__name__)

# criar a interface da documentação da nossa API
swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de chamados",
        "version": "0.1",
        "description": "Projeto da disciplina ADS0021"
    }
})

"""
Variáveis para salvar os dados do chamado - TEMPORÁRIO
"""
chamados = []
proximo_id = 1

"""
ROTAS da APLICAÇÃO
"""

@app.get("/")
def inicio():
    """Rota inicial da aplicação"""
    return {
        "mensagem": "API de chamados em funcionamento"
    }, 200

@app.post("/chamados")
def create_chamado():
    """Cadastrar Chamado
    Esta rota cadastra os chamados na API
    ---
    parameters:
      - name: dados
        in: body
        required: true
        schema:
            type: object
            required: [titulo, descricao, solicitante, prioridade]
            properties:
                titulo:
                    type: string
                    example: Impressora sem conexão
                descricao:
                    type: string
                    example: A impressora não aparece na rede.
                solicitante:
                    type: string
                    example: Ana
                prioridade:
                    type: string
                    example: media
    responses:
      200:
        description: Chamado criado
    """

    # Declara as variáveis globais
    global chamados
    global proximo_id

    dados = request.get_json()

    # Cria o chamado com ID único e status inicial "aberto"
    chamado = {
        "id": proximo_id,
        "titulo": dados.get("titulo"),
        "descricao": dados.get("descricao"),
        "solicitante": dados.get("solicitante"),
        "prioridade": dados.get("prioridade"),
        "status": "aberto",
    }

    # Adiciona o novo chamado à lista de chamados
    chamados.append(chamado)

    # Incrementa o próximo ID
    proximo_id += 1

    # Retorna o chamado criado com status HTTP 201
    return chamado, 201


@app.get("/chamados")
def read_chamados():
    return chamados, 200


@app.get("/chamados/<int:chamado_id>")
def read_chamado_by_id(chamado_id):
    """Retorna o chamado que tem id == chamado_id"""
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {"mensagem": "Chamado não encontrado"}, 404


@app.put("/chamados/<int:chamado_id>")
def update_chamado_by_id(chamado_id):
    # 1 - Localizar o chamado que o cliente/usuário quer editar
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            # 2 - Obter os dados enviados pelo cliente
            dados = request.get_json()

            # 3 - Atualizar apenas os campos editáveis, preservando o ID
            chamado["titulo"] = dados.get("titulo", chamado["titulo"])
            chamado["descricao"] = dados.get("descricao", chamado["descricao"])
            chamado["solicitante"] = dados.get("solicitante", chamado["solicitante"])
            chamado["status"] = dados.get("status", chamado["status"])
            chamado["prioridade"] = dados.get("prioridade", chamado["prioridade"])

            # 4 - Retornar o chamado atualizado com status HTTP 200
            return chamado, 200

    return {"mensagem": "Chamado não encontrado"}, 404


@app.delete("/chamados/<int:chamado_id>")
def delete_chamado_by_id(chamado_id):
    # 1 - Localizar o chamado que o cliente/usuário quer excluir
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - Excluir o chamado da lista
            chamados.pop(indice)

            # 3 - Retornar status HTTP 204 sem corpo
            return "", 204

    return {"mensagem": "Chamado não encontrado"}, 404
