from flask import Flask, request, jsonify, make_response
from produtos import *

app = Flask(__name__)

@app.route('/')
def index():
    return "api funcionando"

# lista os primeiros n produtos
@app.route('/produtos/<int:n>', methods=['GET'])
def lista_n_produtos(n):
    todos_p = all_produtos()
    if n > len(todos_p):
        return make_response(jsonify({"ERRO": f"Numero maior que total de produtos ({len(todos_p)})"}), 400)
    return make_response(jsonify(todos_p[:n]), 200)

# consulta por string 
@app.route('/produtos/consulta/<string:valor>', methods=['GET'])
def produtos_string(valor):
    todos_p = all_produtos()
    resultados = [p for p in todos_p 
                 if any(isinstance(p[campo], str) and valor.lower() in str(p[campo]).lower() 
                        for campo in p if campo != 'id')]
    if not resultados:
        return make_response(jsonify({"ERRO": "Nenhum produto encontrado"}), 404)
    return make_response(jsonify(resultados), 200)

# consulta com filtros
@app.route('/produtos/filtrar', methods=['POST'])
def filtra_produtos():
    filtros = request.get_json()
    if not filtros:
        return make_response(jsonify({"ERRO": "JSON de filtros não fornecido"}), 400)
    todos_p = all_produtos()
    resultados = todos_p.copy()
    
    for campo, valor in filtros.items():
        if isinstance(valor, str):
            resultados = [p for p in resultados if campo in p and str(p[campo]).lower() == valor.lower()]
        else:
            resultados = [p for p in resultados if campo in p and p[campo] == valor]
    
    return make_response(jsonify(resultados), 200)

# lista todos 
@app.route('/produtos', methods=['GET'])
def get_all():
    return make_response(jsonify(all_produtos()), 200)

# busca por id 
@app.route('/produtos/id/<int:id>', methods=['GET'])
def busca_id(id):
    produto = produto_id(id)
    if produto is None:
        return make_response(jsonify({"ERRO": "Produto não encontrado"}), 404)
    return make_response(jsonify(produto), 200)

# adiciona 
@app.route('/produtos', methods=['POST'])
def adiciona_produto():
    dados = request.get_json()
    campos_obrigatorios = ['nome', 'categoria', 'preco', 'estoque']
    for campo in campos_obrigatorios: 
        if campo not in dados:
            return make_response(jsonify({"ERRO": f"Campo '{campo}' é obrigatório"}), 400)
    novo_produto = {
        "nome": dados['nome'],
        "categoria": dados['categoria'],
        "preco": float(dados['preco']),
        "estoque": int(dados['estoque'])
    }
    produto_salvo = add_produto(novo_produto)
    return make_response(jsonify({"mensagem": "Produto adicionado", "produto": produto_salvo}), 201)

# atualiza 
@app.route('/produtos/<int:id>', methods=['PUT'])
def atualiza_produto(id):
    dados = request.get_json()
    produto = atualiza_produto(id, dados)
    if produto is None:
        return make_response(jsonify({"ERRO": "Produto nao encontrado"}), 404)

    return make_response(jsonify({"msg": "Produto atualizado", "Produto": produto}), 200)

# apaga
@app.route('/produtos/<int:id>', methods=['DELETE'])
def apaga_produto(id):
    produto = produto_id(id)
    if produto is None:
        return make_response(jsonify({"ERRO": "Produto nao encontrado"}), 404)
    deleta_produto(id)
    return make_response(jsonify({"mensagem": "Produto removido"}), 200)

if __name__ == '__main__':
    app.run(debug=True, port=5000)