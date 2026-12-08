from flask import Flask, request

app = Flask(__name__)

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
    }

@app.post("/chamados")
def create_chamado():
    """Salva o chamado"""
    global chamados
    global proximo_id

    chamado = request.get_json()

    # Adiciona id ao chamado
    chamado["id"] = proximo_id

    # Adiciona status ao chamado
    chamado["status"] = "aberto"

    # Adicona o novo chamado à nossa lista de chamados
    chamados.append(chamado)

    #Incrementa o próximo id
    proximo_id += 1

    # Retorna o próprio chamado criado com status HTTP 201
    return chamado, 201


@app.get("/chamados")
def get_chamados():
    return chamados, 200


@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    """Retorna o chamado que tem id == chamado_id"""
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {"mensagem": "Chamado não encontrado"}, 404

@app.put("/chamados/<int:chamado_id>")
def update_chamdo_by_id(chamado_id):

    ## 1 - Localizar o chamdo que o cliente/usuário quer editar
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            ## 2 - Obter os dados do cliente
            dados = request.get_json()

            ## 3 - Atualizar as informações
            dados["id"] = chamado_id
            chamados[indice] = dados

            ## 4 - Retornar o resultado para o cliente
            return {
                "message":"Chamado editado",
                "chamdo": dados
            }, 200

    return {"mensagem": "Chamado não encontrado"}, 404